"""Verify the frozen inventory against accepted artifacts. Run after Wave L using existing receipts."""
from collections import Counter,defaultdict
import csv,io,json,time
from ..ledger.working import (D,ROOT,inventory,lock,cache_states,put,current,base,load,check,
                               digest,utc,hash_object,read)
from ..review.working import confirm
from ..registry.working import pilots
from mcp_server.functions.search_functional_blocks.working import working as search


def tabulate(name,items,fields):
    out=io.StringIO(newline='')
    writer=csv.DictWriter(out,fieldnames=fields,lineterminator='\n',extrasaction='ignore')
    writer.writeheader()
    writer.writerows(items)
    put(D/'reconciliation'/name,out.getvalue())


def rank(data,counts):
    k=data['short']
    for r,c in data['components'].items():
        if c['physical_bom'] and not c['oomp_id']:
            key=(c['value'] or c['symbol'],c['footprint'],c.get('candidate_id') or '')
            counts[key].append((k,r))
    for r,c in data['evidence'].get('mechanical_bom',{}).items():
        counts[c['value'],c['footprint'],''].append((k,r))


def missing(counts):
    result=[]
    priority=sorted(counts,key=lambda k:(-len({r[0] for r in counts[k]}),-len(counts[k]),k))
    for i,key in enumerate(priority,1):
        hits=counts[key]
        result.append(dict(rank=i,boards=len({r for r,_ in hits}),instances=len(hits),value=key[0],
            footprint=key[1],candidate_only=key[2],examples=' '.join('/'.join(h) for h in hits)))
    tabulate('missing_components.csv',result,'rank boards instances value footprint candidate_only examples'.split())


def origins(hits):
    """IDs include their reservation source. Resolve current examples via reviewed memberships."""
    assignments=defaultdict(set)
    for hit in hits:
        assignments[hit['part']].add(hit['board'])
    index=load(D/'parts.json')
    result=[]
    used=set()
    for entry in load(D/'reservations.json').values():
        part,origin=entry['part'],entry['source']
        if part in used or part not in assignments or origin in assignments[part]:
            continue
        used.add(part)
        record=index[part]
        current_examples={r['board'] for r in record['examples']}
        check(assignments[part]<=current_examples,'missing current page examples '+part)
        result.append(dict(part=part,original_reservation=origin,active_boards=' '.join(sorted(current_examples))))
    tabulate('historical_origins.csv',sorted(result,key=lambda v:v['part']),
             ['part','original_reservation','active_boards'])
    return len(result)


def verify():
    started=time.monotonic()
    rows,old,absent=inventory()
    check(not absent,'live inventory drift')
    cache_states()
    waves=set(r['wave'] for r in rows)
    check(all((D/'reviews'/(w+'.md')).exists() for w in waves),'outstanding wave review')
    from .repairs.working import revisit
    repairs=revisit(rows)
    evidence={x['short']:x for x in load(D/'reviews/B-electrical.json')['boards']}
    images=load(D/'reviews/B-visual.json')['boards']
    known={r['project_id']:r['short'] for r in rows}
    events=Counter()
    last={}
    for raw in (D/'events.jsonl').read_bytes().splitlines():
        e=json.loads(raw)
        i=e['project_id']
        check(i in known,'out-of-scope event '+i)
        last[i]=e
        events[i]+=1
    board_index=defaultdict(list)
    hits=load(D/'search.json')+load(D.parent.parent/'block_search.json')
    for hit in hits:
        board_index[hit['project']].append((hit['block'],hit['part']))
    check(set(board_index)<={r['project_id'] for r in rows+old},'index outside snapshot')
    headers=load(D/'headers/manifest.json')
    verified=[]
    errors=[]
    components=defaultdict(list)
    from ..comparisons.working import collect,comparisons
    groups=defaultdict(list)
    baseline={p['short']:p for p in pilots()}
    for number,r in enumerate(old+rows,1):
        if number%200==0:
            print('Reconciled',len(verified),'of',len(old)+len(rows),len(errors),'discrepancies',flush=True)
        k=r['short']
        i=r['project_id']
        try:
            if k in baseline:
                data=baseline[k]
                state=dict(status='complete',reason='Original reviewed pilot')
            else:
                state=current(r)
                check(state['project_id']==i and state['short']==k,'ledger identity')
                check(not state.get('lease') and last[i]['stage']==state['stage'] and
                      last[i]['status']==state['status'],'journal mismatch')
                if state['status']=='blocked':
                    check(state['reason'],'no blocking reason')
                    verified.append(dict(r,status='blocked',reason=state['reason'],events=events[i]))
                    continue
                check(state['stage']=='reviewed','pending decision')
                _,status,proof=confirm(r,evidence,images)
                check(status==state['status'],'gate changed')
                for field in ('machine','electrical','visual','audit'):
                    if field in proof:
                        check(state['review'].get(field)==proof[field],'changed receipt '+field)
                data=load(base(r)/'analysis/functional_blocks.yaml')
            check(data['project_id']==i and data['short']==k,'artifact identity')
            check(headers[k]['source']==digest(base(r)/'analysis/functional_blocks.yaml'),'header source')
            expected=Counter((b['id'],b['part_id']) for b in data['blocks'])
            check(expected==Counter(board_index[i]),'search inventory')
            response=search(board=i,limit=50)
            check(response['total']==len(data['blocks']),'MCP membership')
            check(response['board_review']['status']==('pilot' if k in baseline else state['status']),'MCP status')
            for f in ('README.md','README_AI.md'):
                check((base(r).parent/f).exists(),'documentation '+f)
            for ext in ('pdf','png','html'):
                check((base(r)/'presentation'/('functional_blocks.'+ext)).stat().st_size>0,'asset '+ext)
            parts=[c for c in data['components'].values() if c['physical_bom']]
            matched=sum(bool(c.get('oomp_id')) for c in parts)
            candidates=sum(bool(c.get('candidate_id')) and not c.get('oomp_id') for c in parts)
            unknown=len(parts)-matched-candidates+len(data['evidence'].get('mechanical_bom',{}))
            rank(data,components)
            collect(data,state['status'],data['owner'],groups)
            if state['status']=='non-electrical':
                check(not data['blocks'] and not data['terminal_count'] and data['observations'],'non-electrical evidence')
            reason=data['observations'] if state['status']=='non-electrical' else state['reason']
            verified.append(dict(short=k,project_id=i,wave=r.get('wave','pilot'),status=state['status'],
                blocks=len(data['blocks']),terminals=sum(len(c['pins']) for c in data['components'].values()),
                matched=matched,candidates=candidates,unknown=unknown,headers=len(headers[k]['items']),
                events=events[i],reason=reason,analysis_sha256=headers[k]['source']))
        except Exception as exc:
            errors.append(dict(short=k,project_id=i,reason=type(exc).__name__+' '+str(exc)))
            print(k,errors[-1]['reason'][:200],flush=True)
    folder=D/'reconciliation'
    put(folder/'failures.json',errors)
    check(not errors,'resolve reconciliation discrepancies before issuing totals')
    check(len(verified)==len({x['project_id'] for x in verified})==len(rows)+len(old),'coverage')
    fields='wave short project_id status blocks terminals matched candidates unknown headers events reason analysis_sha256'.split()
    tabulate('boards.csv',verified,fields)
    missing(components)
    matches=list(comparisons(groups))
    tabulate('design_comparisons.csv',matches,
        'path vendors boards public_ids placements schematics route_summaries contact_signature examples parts'.split())
    from .decisions.working import write
    decisions=write(verified)
    accepted={r['short'] for r in verified if r['status']=='complete'}
    approved_hits=[h for h in hits if h['board'] in accepted]
    designs=Counter(h['part'] for h in approved_hits)
    scope={s:{field:sum(x.get(field,0) for x in verified if x['status']==s) for field in fields[4:11]}
           for s in ['complete','non-electrical','partial','blocked']}
    check(len(approved_hits)==scope['complete']['blocks'],'complete design count')
    totals=dict(repairs=repairs,by_status=scope,complete_designs=len(designs),reuse_occurrences=len(approved_hits)-len(designs),
        repeated_designs=sum(n>1 for n in designs.values()),cross_source_labels=sum(len(r['vendors'].split())>1 for r in matches),
        historical_origins=origins(hits),decisions=decisions,checked=utc(),duration_s=round(time.monotonic()-started,2),inventory=digest(D/'snapshot.yaml'),
        queue=digest(D/'queue.csv'),events=digest(D/'events.jsonl'),boards=len(verified),
        status=dict(Counter(x['status'] for x in verified)),
        counts={field:sum(x.get(field,0) for x in verified) for field in fields[4:11]},
        comparisons=len(matches),comparison_file=digest(folder/'design_comparisons.csv'),
        records=digest(folder/'boards.csv'),missing_components=digest(folder/'missing_components.csv'))
    put(folder/'summary.json',totals)
    from .vendors.working import compare
    compare()
    print(load(folder/'summary.json'))


if __name__=='__main__':
    with lock():
        verify()

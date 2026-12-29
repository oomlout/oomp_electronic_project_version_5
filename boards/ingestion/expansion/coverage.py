"""Report evidence and priorities without promoting locally inspected boards."""
from collections import Counter,defaultdict
from datetime import datetime,timezone
import json
import shutil
from .inventory import D,ROOT,put,read
from .working import INDEX
from boards.definitions.sources.working import checksum


def rank(evidence):
    return [dict(rank=i+1,identity=k,boards=len({row['board'] for row in evidence[k]}),
                 occurrences=len(evidence[k]),instances=evidence[k])
            for i,k in enumerate(sorted(evidence,key=lambda key:(-len({r['board'] for r in evidence[key]}),
                                                             -len(evidence[key]),key)))]


def collect():
    ledger=json.loads(INDEX.read_bytes())
    from .hold_recovery import report
    report(ledger)
    stats=Counter()
    pending=defaultdict(list)
    models=defaultdict(list)
    rows=[]
    problems=[]
    for r in ledger.values():
        if r['status'] not in ('partial','verified locally','complete'):continue
        proof=D/'proof'/(r['key']+'.json')
        if not proof.exists():
            problems.append([r['key'],'missing proof'])
            continue
        data=json.loads(proof.read_bytes())
        board=ROOT/'parts'/r['id']
        n=board/'oomp_normalized'
        def verified(path):
            key=path.relative_to(ROOT).as_posix()
            if data['files'].get(key)!=checksum(path):raise ValueError('Changed '+key)
            return json.loads(path.read_bytes())
        try:
            matches=verified(n/'oomp/matches.json')['references']
            view=verified(n/'oomp/model_references.json')
            doc=verified(n/'analysis/functional_blocks.yaml')
            counts=verified(n/'presentation/part_counts.json')
            verified(n/'oomp/validation.json')
        except (ValueError,IOError) as error:
            problems.append([r['key'],str(error)])
            continue
        stats['sealed']+=1
        stats['terminals']+=doc['terminal_count']
        stats['modules']+=len(doc['blocks'])
        stats['nested']+=sum(len(b.get('nested',[])) for b in doc['blocks'])
        stats['footprints']+=counts['pcb_footprint_count']
        stats['matched']+=counts['matched_component_count']
        stats['unmatched']+=counts['unmatched_physical_component_count']
        model_counts=view['counts']
        flags=[]
        if model_counts['missing_model']:flags.append('missing models')
        if model_counts['placement_review']:flags.append('check placement')
        if not model_counts['placed']:flags.append('no model placements')
        if model_counts['unmatched']:flags.append('unmatched footprints')
        if not flags:stats['all_models_registered']+=1
        if model_counts['placed'] and not model_counts['missing_model'] and not model_counts['placement_review']:
            stats['registered_matched_models']+=1
        rows.append(dict(id=r['id'],batch=r['batch'],seconds=r.get('seconds'),status=r['status'],
            matched=counts['matched_component_count'],unmatched=counts['unmatched_physical_component_count'],
            pattern=doc['board_pattern'],modules=len(doc['blocks']),issues=doc['issues'],models=model_counts,flags=flags))
        for item in view['placements']:
            if item['status'] in ('missing_model','placement_review'):
                models[item['oomp_id']].append(dict(board=r['id'],reference=item['reference'],reason=item.get('reason')))
        for ref,record in matches.items():
            if record.get('accepted') or record['status'] in ('not_applicable','blocked'):continue
            if not doc['components'].get(ref,{}).get('physical_bom'):continue
            inferred=record['inferred']
            mpn=inferred.get('mpn')
            part=record.get('proposed_oomp_id')
            hint=next((p['oomp_id'] for p in record.get('candidates',[]) if p.get('oomp_id')==part),None)
            desc=[inferred.get(k) or '' for k in ('kind','value','package_size')]
            footprint=doc['components'][ref]['footprint']
            name=mpn if mpn and mpn not in ('-','~','?') else part or ' | '.join([*desc,footprint])
            pending[name].append(dict(board=r['id'],reference=ref,inferred=inferred,footprint=footprint,
                                        candidate=hint,proposed=part,reasons=record['reasons']))
    out=D/'reports'
    put(out/'missing_components.json',rank(pending))
    put(out/'model_review.json',rank(models))
    counts=Counter(r['status'] for r in ledger.values())
    result=dict(utc=datetime.now(timezone.utc).isoformat(),counts=dict(counts),verified_totals=dict(stats),rows=rows,excluded=problems)
    put(out/'coverage.json',result)
    lines=['# Expansion checks','',result['utc'],'',
        f"{len(rows)} boards with verification receipts. {counts['complete']} fully integrated.",
        f"{stats['modules']} modules, {stats['nested']} nested roles and {stats['terminals']} terminals.",
        f"{stats['matched']} matches and {stats['unmatched']} unmatched physical parts.",
        f"{stats['registered_matched_models']} boards have placements with no known model or alignment failures among matches.",
        f"{stats['all_models_registered']} also have no unmatched footprints.",'',
        '[Hold recovery](hold_recovery.md) · [Intake scope](hardware_scope.md) · [Cache search](legacy_cache.md) · [Render readiness](render_readiness.md)','',
        '[Missing parts and candidates](missing_components.json) · [Model review](model_review.json) · [Coverage data](coverage.json)','',
        'Priorities are ordered by distinct boards and then occurrences. Candidate IDs require catalogue review. Model registration does not verify a rendered result.',
        '', '| Board | State | Matched | Unmatched | Modules | Model checks |','|---|---|---:|---:|---:|---|']
    for row in rows:
        k=row['id']
        lines.append(f"| [{k.removeprefix('oomp_project_github_')}](../../parts/{k}/README.md) | {row['status']} | {row['matched']} | {row['unmatched']} | {row['modules']} | {', '.join(row['flags']) or 'clear'} |")
    put(out/'README.md','\n'.join(lines)+'\n')
    print(dict(stats),len(pending),'unresolved groups',len(problems),'unsealed',flush=True)
    return result

if __name__=='__main__':collect()


"""Assemble local MCP and example indexes from the unchanged baseline and verified additions."""
import csv,io,json
from collections import Counter
from .inventory import D,ROOT,LIVE,all_rows,receipt
from boards.functional_blocks.catalogue.ledger.working import put
from boards.functional_blocks.squares.working import read_board,read_part
from boards.functional_blocks.examples.working import canonical,lookup
from boards.functional_blocks.patterns.identity import addresses
from boards.functional_blocks.catalogue.publication.working import search_rows
from boards.definitions.sources.working import checksum
from mcp_server.catalog import working as records
from kicad_agents.work_queue import queue_lock

FB='report/functional_blocks'
CAT=FB+'/harvest/catalogue'
SUMMARY=CAT+'/reconciliation/boards.csv'
SEARCH=CAT+'/search.json'
SQUARES=FB+'/squares/index.js'
PILOTS=FB+'/block_search.json'

def additions():
    ledger=json.loads((D/'ledger.json').read_bytes())
    for row in all_rows():
        v=receipt(row)
        checked=D/'checks'/(v['key']+'.json')
        seal=D/'proof'/checked.name
        if not seal.exists():continue
        status=ledger.get(v['key'],{})
        if (status.get('status') not in ('partial','verified locally','complete')
                or status.get('id')!=v['proposed_id']):
            raise ValueError('Unconfirmed review '+v['key'])
        saved=json.loads(seal.read_bytes())
        proof=json.loads(checked.read_bytes())
        if saved['check']!=proof:raise ValueError('Changed verification '+v['key'])
        k=v['proposed_id']
        board=ROOT/'parts'/k/'oomp_normalized'
        f=board/'analysis/functional_blocks.yaml'
        for target in [f,board/'analysis/circuits.json',board.parent/'README.md',board.parent/'README_AI.md',
                        ROOT/'config/part_details'/k/'functional_blocks.yaml']:
            if saved['files'].get(target.relative_to(ROOT).as_posix())!=checksum(target):
                raise ValueError('Changed input to public indexes '+str(target))
        doc=json.loads(f.read_bytes())
        if (proof['board']!=k or doc['project_id']!=k or len(doc['blocks'])!=proof['modules']
                or doc['terminal_count']!=proof['terminals'] or proof['pattern']!=doc['board_pattern']):
            raise ValueError('Stale functional review '+k)
        issues=list(proof['issues'])
        if proof['models']['missing_model'] or proof['models']['placement_review']:
            issues.append('Review missing models or placement')
        counts=Counter('matched' if c.get('oomp_id') else 'candidates' if c.get('candidate_id') else 'unknown'
                        for c in doc['components'].values() if c.get('physical_bom'))
        summary=dict(wave='Next',short=doc['short'],project_id=k,status='partial' if issues else 'proposed',
             blocks=len(doc['blocks']),terminals=doc['terminal_count'],matched=counts['matched'],
             candidates=counts['candidates'],unknown=counts['unknown'],headers=sum(b['category_path'].startswith('connector/header') for b in doc['blocks']),
             events=0,reason=' | '.join(issues) or doc['review_required'],analysis_sha256=checksum(f))
        yield summary,doc,json.loads((board/'analysis/circuits.json').read_bytes())

def baseline():
    """Read the first inventory independently of later integrations in the live repo."""
    target=D/'baseline_indexes'
    receipt_file=target/'manifest.json'
    expected={k[3:] for k in json.loads((D/'baseline.json').read_bytes()) if k.startswith('id:')}
    if not expected:raise ValueError('Missing baseline')
    files=(SUMMARY,SEARCH,SQUARES,PILOTS)
    if not receipt_file.exists():
        table=list(csv.DictReader(io.StringIO((LIVE/SUMMARY).read_text('utf-8-sig'))))
        if len(table)!=len(expected) or {r['project_id'] for r in table}!=expected:
            raise ValueError('Initial complete index required')
        previous={name:checksum(LIVE/name) for name in files}
        for name in files:put(target/name,(LIVE/name).read_bytes())
        if any(previous[name]!=checksum(target/name) or previous[name]!=checksum(LIVE/name) for name in files):
            raise ValueError('Baseline changed during snapshot')
        put(receipt_file,dict(plan=checksum(ROOT/'plan.json'),files=previous))
    manifest=json.loads(receipt_file.read_bytes())
    if manifest['plan']!=checksum(ROOT/'plan.json') or any(
            manifest['files'][name]!=checksum(target/name) for name in files):
        raise ValueError('Baseline snapshot drift')
    return target,expected


def merge():
    if LIVE==ROOT:raise ValueError('Only in isolated staging')
    original,expected=baseline()
    old=json.loads((original/SQUARES).read_bytes().split(b'=',1)[1].strip(b';\r\n '))
    prior=csv.DictReader(io.StringIO((original/SUMMARY).read_text('utf-8-sig')))
    rows=list(prior)
    if {r['project_id'] for r in rows}!=expected:raise ValueError('Baseline ID drift')
    if {r['short'] for r in rows}!=set(old['boards']) or len(rows)!=len(expected):
        raise ValueError('Recheck baseline before extending')
    new={}
    search=json.loads((original/SEARCH).read_bytes())
    numbers=lookup()
    base=json.loads((ROOT/'build/mcp/catalog.json').read_bytes())
    indexed={r['id']:r for r in base['boards'] if r['short'] in old['boards']}
    if len(indexed)!=len(rows) or base['version']!=records.VERSION:raise ValueError('Check MCP baseline version')
    for row,d,c in additions():
        s=d['short']
        if s in old['boards'] or d['project_id'] in indexed:raise ValueError('ID collision '+s)
        meta=records.record(d['project_id'])
        if meta['provisional'] or not meta['schematic_cached']:raise ValueError('Missing MCP evidence '+s)
        indexed[meta['id']]=meta
        rows.append(row)
        new[s]=row
        old['boards'][s]=[d['title'],row['status'],c['pattern'],False]
        old['circuits'][s]=c
        search.extend(dict(h,expansion=True) for h in search_rows(d))
        for block in read_board(row)['blocks']:
            key='/'.join(block['path'])
            old['designs'].setdefault(key,[]).append([s,block['id']])
            old['examples'][key]=numbers[key.replace('/','_')]
            simple=canonical(block['path'])
            if not key.startswith('/'.join(simple)+'/'):old['renamed'][key]=simple
            for item in block['items']:
                name=item['match']
                if name and name not in old['parts']:old['parts'][name]=read_part(name)
    addresses(old['circuits'])
    for s in new:old['boards'][s][2]=old['circuits'][s]['pattern']
    out=io.StringIO()
    w=csv.DictWriter(out,fieldnames=prior.fieldnames,lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    put(ROOT/SUMMARY,out.getvalue())
    put(ROOT/PILOTS,(original/PILOTS).read_bytes())
    put(ROOT/SEARCH,search)
    put(ROOT/SQUARES,'window.library='+json.dumps(old,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')+';')
    put(records.CACHE,dict(version=records.VERSION,boards=list(indexed.values()),errors=base['errors']))
    print(len(rows),'indexed boards',len(search),'search entries',flush=True)
    return new

def verify(new):
    from boards.functional_blocks.mcp.working import catalogue,search
    from mcp_server.functions.get_board_blocks.working import working
    verified={}
    for s,row in new.items():
        k=row['project_id']
        if records.resolve(s)['id']!=k:raise ValueError('Board search mismatch')
        if catalogue()[0][s]['project']!=k:raise ValueError('Functional index mismatch')
        result=working(s,block='B1',view='terminals')
        hits=search(s,'board','',[],'','','',0,5)
        if s not in json.dumps(result) or k not in json.dumps(hits):raise ValueError('Functional query mismatch '+s)
        verified[s]=dict(project=k,blocks=row['blocks'],terminals=row['terminals'],status=row['status'],checksum=row['analysis_sha256'])
    put(D/'mcp_checks.json',verified)
    print(len(verified),'verified by board ID, function search and terminal detail')

if __name__=='__main__':
    with queue_lock(D/'indexes'):
        verify(merge())

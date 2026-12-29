"""Separate integrated render requests from locally prepared or provisional boards."""
from collections import Counter
from datetime import datetime,timezone
import json
from .inventory import D,LIVE,ROOT,put
from boards.build.render_queue.working import expansion_only,partition
from boards.definitions.sources.working import checksum

def population(counts):
    if counts['missing_model'] or counts['placement_review']:return 'Model review'
    if not counts['placed']:return 'Bare board'
    if counts['unmatched']:return 'Partial population'
    return 'All eligible parts placed'

def report():
    ledger=json.loads((D/'ledger.json').read_bytes())
    named=set()
    for path in (D/'maintenance/registrations').glob('*/pending_live_validation.json'):
        named.update(r['id'] for r in json.loads(path.read_bytes())['boards'])
    rows=[]
    for r in ledger.values():
        key=r.get('id')
        if key not in named:continue
        board=LIVE/'parts'/key
        n=board/'oomp_normalized'
        record=dict(id=key,title=r['title'],key=r['key'],integrated=bool(r.get('verified') and r.get('integrated') and r['status']=='complete' and not r.get('issues')))
        rows.append(record)
        try:
            p=n/'oomp/model_references.json'
            proof=json.loads((D/'proof'/(r['key']+'.json')).read_bytes())
            rel=p.relative_to(LIVE)
            actual=json.loads(p.read_bytes())
            if actual['board_sha256']!=checksum(n/'original_converted/working.kicad_pcb'):
                raise ValueError('Live board and model report disagree')
            if proof['files'][rel.as_posix()]!=checksum(p):
                # Eagle imports create fresh UUIDs. Compare every placement and model by content.
                if checksum(ROOT/rel)!=proof['files'][rel.as_posix()]:raise ValueError('Staged model drift')
                target=json.loads((ROOT/rel).read_bytes())
                def comparable(doc):
                    places=Counter(json.dumps({k:v for k,v in item.items() if k!='footprint_uuid'},sort_keys=True)
                                   for item in doc['placements'])
                    return doc['counts'],doc['project'],doc['model_source'],places
                if comparable(target)!=comparable(actual):raise ValueError('Review model registration')
            counts=actual['counts']
            pending=bool(expansion_only(LIVE,partition([board])[0]))
            record.update(counts=counts,population=population(counts),pending=pending,
                          existing_image=(n/'presentation/images/pcb_studio.png').is_file())
            if not record['integrated']:state='Final checks pending'
            elif not pending:state='Outside render queue'
            else:state=record['population']
            record['state']=state
        except (ValueError,KeyError,OSError) as exc:
            record.update(state='Recheck',error=str(exc))
    totals=Counter(r['state'] for r in rows)
    ready=sum(totals[x] for x in ('Partial population','Bare board','All eligible parts placed'))
    stamp=datetime.now(timezone.utc).isoformat()
    output=['# New boards awaiting rendering','',stamp,'',
            f"**{ready} integrated and queued** · {totals['All eligible parts placed']} with all eligible parts placed · {totals['Partial population']} partially populated · {totals['Bare board']} bare boards",'',
            f"{totals['Final checks pending']} more installed boards await final checks. Staging-only projects are excluded. Counts reflect model registrations before any 3D rendering. Excluded features do not count as unmatched parts.",'',
            '[Machine-readable queue](render_readiness.json) · [Board coverage](README.md) · [Hardware scope](hardware_scope.md) · [Legacy caches](legacy_cache.md)','',
            '| Project | State | Placed | Unmatched | Excluded |','|---|---|---:|---:|---:|']
    for r in sorted(rows,key=lambda r:(r['state'],r['title'].lower())):
        c=r.get('counts',{})
        title=r['title'].replace('|','&#124;')
        output.append(f"| [{title}](../../../../parts/{r['id']}/README.md) | {r['state']} | {c.get('placed','')} | {c.get('unmatched','')} | {c.get('excluded','')} |")
    dest=D/'reports'
    put(dest/'render_readiness.json',dict(utc=stamp,ready=ready,totals=dict(totals),projects=rows))
    put(dest/'render_readiness.md','\n'.join(output)+'\n')
    return ready,dict(totals)

if __name__=='__main__':print(report())


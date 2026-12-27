"""Accept only an independently reviewed packet with the same bytes as its checks."""
from collections import Counter
from ..ledger.working import (D,ROOT,HERE,inventory,base,current,check,read,digest,load,put,lock,event,packet)
from ..working import verified,dashboard
from ..intake.working import inspect
from ..gate.working import gate,library


def confirm(r,electrical,visual):
    k=r['short']
    state=current(r)
    path=base(r)/'analysis/functional_blocks.yaml'
    d=load(path)
    check(state.get('rendered') and not state.get('lease') and state['status']!='blocked','unfinished build')
    check(inspect(r)[0]==state['inputs'],'input drift')
    check(state['analysis_sha256']==digest(D/'analysis'/(k+'.json')),'analysis drift')
    proof=load(D/'checks'/(k+'.json'))
    check(proof['artifacts']==state['artifacts'] and verified(state['artifacts']),'changed artifacts')
    check(proof['hover']==proof['search']==len(d['blocks']),'viewer scope')
    if r['wave']=='L':
        from ..verify.sheets.working import targets
        pages,seen,samples=targets(d)
        result=proof['sheet_checks']
        check(result.get('opened')==(sorted(pages) if len(pages)>1 else []),'sheet index coverage')
        check(result['images']==sorted(pages) and result['selected']==sorted(seen)
              and result['comparisons']==len(samples),'schematic comparison scope')
    index=library()
    for b in d['blocks']:
        record=index[b['part_id']]
        check(any(x['board']==k and x['block']==b['id'] and x['layout']==b['layout'] for x in record['examples']),b['id'])
        for i in range(1,len(b['design_path'])+1):
            p=ROOT.joinpath('navigation',*b['design_path'][:i],'README.md')
            check(p.exists(),p)
    review=dict(machine=digest(D/'checks'/(k+'.json')),hardware='not tested',human='not claimed')
    if r['wave']=='B':
        v=visual[k][-1]
        e=electrical[k]
        check(v['checks']=='passed' and not v['warnings'],'visual findings')
        for name,sha in v['sha256'].items():
            p=D/'contacts'/name if name==r['batch']+'.png' else path if name==path.name else base(r)/'presentation'/name
            check(digest(p)==sha,'visual review changed '+name)
        check(e['electrical_partition']==e['design_reuse']=='accept','electrical review')
        check(e['analysis_sha256']==state['analysis_sha256'] and e['proposal_sha256']==digest(packet(r)/'proposal.yaml'),'proposal changed')
        check(e['pins']==d['terminal_count'] and e['blocks']==len(d['blocks']) and not d['issues'],'electrical coverage')
        for b in d['blocks']:
            check(e['designs'][b['id']]['part_id']==b['part_id'],'reuse identity')
        review.update(electrical=digest(D/'reviews/B-electrical.json'),visual=digest(D/'reviews/B-visual.json'),
            worker_seconds=read(packet(r)/'notes.yaml').get('elapsed_seconds'))
        status='complete'
    elif r['wave']=='R' and d.get('evidence',{}).get('placed_legacy'):
        from ..gate.working import placed_review
        status=placed_review(r,state,d,review)
    elif r['wave']=='R':
        diag=load(D/'repair/diagnostic.json')[k]
        status=diag['recommended_status'].replace('_','-')
        check(status==state['status'] and status in ('partial','non-electrical'),'repair discrepancy')
        review.update(electrical=digest(D/'repair/diagnostic.json'),visual=digest(D/'reviews/R-visual.md'))
    else:
        status=gate(r,state,d,review)
    return state,status,review


def main():
    import sys
    rows,*_=inventory()
    electrical={r['short']:r for r in load(D/'reviews/B-electrical.json')['boards']}
    visual=load(D/'reviews/B-visual.json')['boards']
    counts=Counter()
    with lock():
        from ..ledger.working import cache_states
        cache_states()
        for r in rows:
            if not {r['wave'],r['batch'],r['short']}.intersection(sys.argv[1:]):
                continue
            try:
                s,status,review=confirm(r,electrical,visual)
                if s['review']!=review or s['status']!=status:
                    event(s,'reviewed',status=status,review=review,reason=' | '.join(review.get('limitations',[])) or s.get('reason',''),next='repair evidence' if status=='partial' else 'final reconciliation')
                counts[status]+=1
            except Exception as exc:
                counts['failure']+=1
                print(r['short'],str(exc)[:210])
        dashboard(rows)
        if not counts['failure']:
            from ..coverage.working import report
            for wave in dict.fromkeys(r['wave'] for r in rows):
                if wave in sys.argv[1:]:
                    report(rows,wave)
    print(dict(counts))
    check(not counts['failure'],'review failures')


if __name__=='__main__':
    main()

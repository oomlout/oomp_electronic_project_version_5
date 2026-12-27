"""Resume a local harvest at a verified board checkpoint. Never call a publishing action."""
import argparse, time, traceback, csv, io
from collections import Counter
from .ledger.working import (ROOT,D,HERE,check,inventory,lock,load,read,put,digest,hash_object,current,
                              state,lease,finish,event,packet,base,utc)
from .intake.working import inspect
from .partition.working import partition


def dashboard(rows):
    from .ledger.working import warm
    warm(rows)
    states=[s for r in rows if (s:=current(r))['stage']!='queued']
    cols='wave batch short project_id source complexity status stage worker attempt started finished duration_s terminals blocks matched candidates unknown bytes reason next'.split()
    stream=io.StringIO(newline='')
    writer=csv.DictWriter(stream,fieldnames=cols,extrasaction='ignore',lineterminator='\n')
    writer.writeheader()
    writer.writerows(states)
    put(D/'progress.csv',stream.getvalue())
    table=['# Local catalogue harvest','','[Progress by full ID](progress.csv) · [Events](events.jsonl) · [Frozen assignments](queue.csv)',
           '', 'Run `.\\.venv\\Scripts\\python.exe -m boards.functional_blocks.catalogue.working --resume` from the repository root.',
           '', 'Ten previous boards are held separately for regression checks. Staged records still need acceptance.',
           '', '| Wave | Queue | Staged | Complete | Non-electrical | Partial | Blocked | Pending / active |',
           '|---|---:|---:|---:|---:|---:|---:|---:|']
    for w,n in Counter(r['wave'] for r in rows).items():
        counts=Counter(r['status'] for r in states if r['wave']==w)
        vals=[counts[k] for k in ('staged','complete','non-electrical','partial','blocked')]
        table.append('| '+' | '.join(map(str,[w,n,*vals,n-sum(vals)]))+' |')
    table.extend(['','## Open evidence and build failures',''])
    for s in states:
        if s.get('reason'):
            table.append(f"- {s['short']} · {s['reason'][:250]}")
    if len(states)==len(rows) and all(s['stage']=='reviewed' for s in states):
        table[6]='This table counts the 1,873 assignments. The [full inventory](reconciliation/boards.csv) adds ten reviewed pilots.'
        table[4:4]=['[Closing review](reviews/M.md) · [Open decisions](reconciliation/decisions.md) · '
                    '[Ranked components](reconciliation/missing_components.csv) · '
                    '[Design comparisons](reconciliation/design_comparisons.csv)','']
    table[4:4]=['[Functional blocks](../../../../navigation/functional_block/CATALOGUE.md) · '
                '[Board patterns](../../../../navigation/board_pattern/CATALOGUE.md) · '
                '[Headers by function](../../../../navigation/functional_block/connector/header/BY_FUNCTION.md) · [Contact sheets](contacts) · [Coverage](coverage) · [Reviews](reviews)','']
    put(D/'dashboard.md','\n'.join(table)+'\n')


def verified(files):
    return all((ROOT/p).exists() and digest(ROOT/p)==sha for p,sha in files.items())


def process(row,recipe,decisions,options):
    data=current(row)
    short=row['short']
    from .families.working import active
    placed=row['wave']=='R' and active(row)
    render_recipe=options.render_recipe
    if row['wave']=='F':
        render_recipe=hash_object([render_recipe,digest(HERE/'rails/working.py')])
    if row['wave'] in 'GHIJKL' or placed:
        if row['wave'] in 'IJKL' or placed:
            render_recipe=hash_object([render_recipe,digest(HERE/'pixel_chain/working.py')])
        if row['wave']=='H':
            render_recipe=hash_object([render_recipe,digest(HERE/'signals/working.py')])
        from .headers.working import OVERRIDES
        render_recipe=hash_object([render_recipe,digest(HERE/'headers/working.py'),
            digest(HERE/'rails/working.py'),OVERRIDES.get(short,{})])
    dest=D/'analysis'/(short+'.json')
    decision=decisions.get(short,{})
    for retry in range(3):
        try:
            before=dict(data)
            inputs=inspect(row)
            deps=[recipe,decision,inputs[0]]
            if placed:
                if short=='bd9b26':
                    deps.append(digest(HERE/'recovery/sites/working.py'))
                deps.extend([digest(HERE/'recovery/working.py'),digest(HERE/'recovery/placed/working.py')])
            if row['wave'] not in ('B','R') or placed:
                deps.extend([options.derive_recipe,options.binding_profile])
                if row['wave']=='D':
                    deps.append(options.adapter_recipe)
                if short in options.corrections:
                    deps.append(options.correction_recipe)
            from .overlay.working import TARGETS
            from .families.working import WAVES,detail
            if active(row):
                deps.extend([options.family_recipe,detail(row)])
            from .implicit.working import CASES,EXTRA
            from .recovery.units.working import CASES as UNIT_CASES
            if short in UNIT_CASES:
                deps.append(digest(HERE/'recovery/units/working.py'))
            from .recovery.shield.working import CASES as SHIELDS
            if short in SHIELDS:
                deps.extend([digest(HERE/'recovery/shield/working.py'),digest(D/'repair/native'/short/'shield.xml')])
            from .pinless.working import LABELS
            if short in LABELS or short in ('414fb5','fd2db5'):
                deps.append(digest(HERE/'pinless/working.py'))
            from .component_check.working import REVISIT
            if short in REVISIT or row['wave'] in 'KL':
                deps.append(digest(HERE/'component_check/working.py'))
            if short in CASES or short in EXTRA:
                deps.append(digest(HERE/'implicit/working.py'))
            if short in TARGETS or detail(row).get('overlay'):
                deps.append(digest(HERE/'overlay/working.py'))
            key=hash_object(deps)
            same=data.get('key')==key and dest.exists() and data.get('analysis_sha256')==digest(dest)
            if same and not data.get('lease') and data['status'] not in ('blocked','pending') and verified(data['artifacts']):
                if options.analysis_only or (data.get('rendered') and data.get('render_recipe')==render_recipe):
                    print(short,'unchanged')
                    return
            previous_status,previous_reason,previous_action=data['status'],data.get('reason',''),data.get('next','')
            lease(data)
            if not same:
                prior=(data.get('analysis_sha256'),data.get('rendered'),data['artifacts'],data.get('review'),data.get('render_recipe'))
                event(data,'verified',key=key,inputs=inputs[0],analysis_sha256=None,artifacts={},rendered=False,
                      review={},next='partition')
                doc=partition(row,inputs,decision)
                h=put(dest,doc)
                if prior[0]==h and prior[1] and prior[4]==render_recipe and verified(prior[2]):
                    event(data,'reverified',analysis_sha256=h,artifacts=prior[2],rendered=True,review=prior[3])
                    finish(data,previous_status,previous_reason,previous_action)
                    if before.get('stage')=='reviewed':
                        event(data,'reviewed')
                    print(short,'unchanged after validation')
                    return
                parts=[p for p in doc['components'].values() if p['physical_bom']]
                matched=sum(bool(p['oomp_id']) for p in parts)
                candidates=sum(bool(p['candidate_id']) for p in parts)
                event(data,'analysis',analysis_sha256=h,terminals=doc['terminal_count'],blocks=len(doc['blocks']),
                    matched=matched,candidates=candidates,unknown=len(parts)-matched-candidates+len(doc['evidence'].get('mechanical_bom',{})),bytes=dest.stat().st_size,
                    next='generate and review')
                if options.interrupt_after==short:
                    raise SystemExit(75)
            else:
                doc=load(dest)
                event(data,'reused_analysis',next='generate and review')
            if not options.analysis_only:
                from .publication.working import generate
                generate(row,doc,data)
                data['render_recipe']=render_recipe
            reason=' | '.join(doc['issues'])
            non=doc.get('review_status')=='non-electrical'
            if (before.get('stage')=='reviewed' and data['artifacts']==before.get('artifacts')
                  and data['analysis_sha256']==before.get('analysis_sha256')):
                data['review']=before['review']
                finish(data,before['status'],before['reason'],before['next'])
                event(data,'reviewed')
                print(short,'retained verified review')
                return
            finish(data,'non-electrical' if non else 'partial' if reason else 'staged',reason,
                   'verify final artifacts' if non else 'repair evidence' if reason else 'independent review')
            print(short,data['status'],data['terminals'],data['blocks'],data['duration_s'],reason[:80],flush=True)
            return
        except Exception as exc:
            if not data.get('lease'):
                lease(data)
            transient=isinstance(exc,(PermissionError,TimeoutError,InterruptedError,ConnectionError))
            put(D/'errors'/f"{short}-{data['attempt']}.txt",traceback.format_exc())
            finish(data,'blocked',f'{type(exc).__name__}: {exc}','inspect error and retry')
            print(short,data['reason'][:140],flush=True)
            if not transient or retry==2:
                return
            time.sleep(2**retry)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    mode=p.add_mutually_exclusive_group(required=True)
    mode.add_argument('--resume',action='store_true')
    mode.add_argument('--wave')
    mode.add_argument('--batch')
    mode.add_argument('--board')
    mode.add_argument('--targets',nargs='+',help='Revisit an explicit set of assigned short IDs')
    mode.add_argument('--check',action='store_true')
    p.add_argument('--interrupt-after',metavar='SHORT')
    p.add_argument('--analysis-only',action='store_true')
    options=p.parse_args()
    rows,old,missing=inventory()
    if options.check:
        print(len(rows),'assignments',len(old),'baselines',len(missing),'missing')
        return
    decisions=read(HERE/'decisions.yaml')
    from .corrections.working import IDS
    options.corrections=IDS
    options.correction_recipe=hash_object([digest(HERE/'corrections/working.py'),digest(HERE/'corrections/c_review.yaml')])
    options.family_recipe=hash_object([digest(HERE/'families/working.py'),digest(HERE/'adapters/working.py')])
    options.adapter_recipe=hash_object([digest(HERE/'adapters/working.py'),digest(HERE/'adapters/overrides.yaml')])
    options.derive_recipe=digest(HERE/'derive/working.py')
    options.binding_profile=hash_object([current(r).get('analysis_sha256') for r in rows if r['wave']=='B'])
    options.render_recipe=hash_object([digest(p) for p in [
        HERE/'registry/working.py',HERE/'drawing/working.py',HERE/'drawing/vector/working.py',HERE/'viewer/working.py',
        HERE/'viewer/viewer.js',HERE/'publication/working.py',HERE.parent/'nested/working.py']])
    recipe=[digest(p) for p in (HERE/'intake/working.py',HERE/'partition/working.py',
        HERE.parent/'analysis/working.py',ROOT/'config/functional_blocks/taxonomy.yaml')]
    with lock():
        from .ledger.working import cache_states
        cache_states()
        selected=[r for r in rows if options.resume or r['wave']==options.wave or r['batch']==options.batch
                  or r['short']==options.board or r['short'] in (options.targets or [])]
        check(selected,'unknown selection')
        if options.targets:
            check({r['short'] for r in selected}==set(options.targets),'outside frozen queue')
        resume_errors={}
        if options.resume:
            from .restart.closed.working import closed
            from .review.working import confirm
            selected,resume_errors=closed(selected,confirm)
            selected.sort(key=lambda row:row['wave']!='R')
        batches=list(dict.fromkeys(r['batch'] for r in selected))
        for batch in batches:
            for row in selected:
                if row['batch']!=batch:
                    continue
                if row['project_id'] in missing:
                    event(current(row),'quarantine',status='blocked',reason='inventory drift',next='restore exact ID')
                    continue
                if row['wave']=='B' and not (packet(row)/'proposal.yaml').exists():
                    print(row['short'],'waiting for evidence packet')
                    continue
                process(row,recipe,decisions,options)
            dashboard(rows)
            if not options.analysis_only:
                from .publication.working import checkpoint,contact
                if options.targets and batch!=batches[-1]:
                    contact(rows,batch)
                else:
                    checkpoint(rows,batch,batches if options.targets else ())
            if options.resume and not (D/'reviews'/(batch[0]+'.md')).exists() and batch==[b for b in batches if b[0]==batch[0]][-1]:
                print('Wave checkpoint due',batch[0])
                break
        check(not resume_errors,'closed wave evidence drift, see affected IDs above')


if __name__=='__main__':
    main()

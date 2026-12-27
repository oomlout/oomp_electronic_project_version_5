"""Assert verified no-op builds do not change board files, neighbours or reservations."""
import sys,time
from concurrent.futures import ThreadPoolExecutor
from ..ledger.working import D,ROOT,current,load,put,digest,inventory,check,utc
from ..working import main as run


def snapshot(files):
    def fingerprint(p):
        stamp=p.stat().st_mtime_ns
        h=digest(p)
        check(p.stat().st_mtime_ns==stamp,'changed during snapshot '+str(p))
        return p.relative_to(ROOT).as_posix(),(h,stamp)
    with ThreadPoolExecutor(max_workers=4) as readers:
        return dict(readers.map(fingerprint,files))


def freeze(rows):
    files=[ROOT/f for r in rows for f in current(r)['artifacts']]
    files.extend(D/f for f in ('events.jsonl','reservations.json','search.json','parts.json','missing_components.csv'))
    return snapshot(files)


def receipts(rows):
    from ..ledger.working import state
    files=[state(r) for r in rows]
    files.extend(D/f for f in ('progress.csv','dashboard.md','snapshot.yaml','queue.csv','headers/manifest.json'))
    for entry in load(D/'headers/manifest.json').values():
        files.extend(ROOT/f for f in entry['files'])
    return snapshot(files)


def main():
    rows,_,_=inventory()
    w=sys.argv[1]
    closed=w=='--closed'
    selected=rows if closed else [r for r in rows if r['wave']==w]
    check(selected,'unknown wave')
    if closed:
        check(all((D/'reviews'/(r['wave']+'.md')).is_file() for r in rows),'outstanding wave review')
        check(all(current(r)['stage']=='reviewed' for r in rows),'open assignments')
        w='M'
    check(all(current(r).get('rendered') for r in selected),'missing output')
    t=time.monotonic()
    before=freeze(rows)
    if closed:
        before.update(receipts(rows))
        print('Captured',len(before),'file hashes and timestamps',flush=True)
    sys.argv=['catalogue','--resume'] if closed else ['catalogue','--wave',w]
    run()
    after=freeze(rows)
    if closed:
        after.update(receipts(rows))
    changes=[k for k in sorted(before.keys()|after.keys()) if before.get(k)!=after.get(k)]
    report=dict(utc=utc(),duration_s=round(time.monotonic()-t,2),wave=w,projects=len(selected),checked=len(before),changed=changes)
    put(D/'reviews'/(w+'-restart.json'),report)
    print(str(report)[:360])
    check(not changes,'unexpected mutations')


if __name__=='__main__':
    main()

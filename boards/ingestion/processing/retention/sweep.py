"""Scan local board workspaces using the same retention policy as production."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import json
import shutil
import time

from project_config import ROOT
from kicad_agents.work_queue import queue_lock
from .working import RUN, STORE, erase, inventory, owned, published, retire, scratch_for
from .checkpoint import compact


def sweep(board, preview, finalize=False):
    try:
        scratch = scratch_for(board)
        with queue_lock(scratch):
            if not any(scratch.glob('run-*')):
                return dict(board=board.name, status='already retired')
            if not (board/'oomp_normalized/oomp/matches.json').exists():
                removed = {}
                for path in scratch.glob('run-*'):
                    if RUN.fullmatch(path.name) and (path/'previous').is_dir() and (path/'publish').is_dir():
                        owned(path)
                        items = inventory(path)
                        if not items[1]:
                            removed[path.name] = erase(items,preview)
                return dict(board=board.name,removed=removed,status='conversion only')
            current = published(board)
            record = dict(board=board.name, **retire(board,current,preview))
            if finalize and current.name != STORE:
                try:
                    record['removed'][current.name] = compact(board,current,preview)
                    record['main'] = STORE
                except (ValueError,KeyError,TypeError,OSError) as exc:
                    record['held'][current.name] = str(exc)
            return record
    except Exception as exc:
        return dict(board=board.name,error=str(exc))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply',action='store_true')
    parser.add_argument('--limit',type=int)
    parser.add_argument('--workers',type=int,default=3)
    parser.add_argument('--compact',action='store_true',help='Also retire successful workspaces')
    parser.add_argument('--after-processor',action='store_true',
                        help='Wait for an older processor to exit before retiring its handoff workspaces')
    args = parser.parse_args()
    start = time.monotonic()
    exclude = set()
    include = None
    if args.after_processor:
        from boards.ingestion.processing.working import OUT, queue
        print('Waiting for the running processor to release its lock',flush=True)
        with queue_lock(OUT,wait=True):
            include = {r['id'] for r in queue()}
        args.compact = True
    if args.compact:
        from boards.ingestion.processing.working import OUT, queue
        try:
            with queue_lock(OUT):
                pass
        except RuntimeError:
            exclude = {r['id'] for r in queue()}
            print('Leaving the active processor handoff for its own cleanup',flush=True)
    boards = [b for b in sorted((ROOT/'parts').glob('oomp_project_github_*')) if b.name not in exclude
              and (include is None or b.name in include)
              and (b/'data_not_in_git/published_sha256.json').is_file()
              and any((b/'data_not_in_git').glob('run-*'))][:args.limit]
    log = ROOT/'data_not_in_git/processing'/('retire-%d.jsonl'%time.time_ns())
    log.parent.mkdir(exist_ok=True,parents=True)
    print(len(boards), 'boards', 'apply' if args.apply else 'preview', log, flush=True)
    count = size = 0
    reasons = Counter()
    with log.open('x', encoding='utf8',buffering=1) as stream, ThreadPoolExecutor(args.workers) as pool:
        for i,record in enumerate(pool.map(lambda b:sweep(b,not args.apply,args.compact), boards),1):
            print(json.dumps(record),file=stream)
            removed = record.get('removed',{})
            count += len(removed)
            size += sum(removed.values())
            reasons.update(s.split(':')[0][:28] for s in record.get('held',{}).values())
            if 'error' in record:
                reasons[record['error'][:28]] += 1
            if i%100==0 or i==len(boards):
                print(i,count,'runs',round(size/2**30,3),'GiB',round(shutil.disk_usage(ROOT).free/2**30,2),
                      'GiB free',round(time.monotonic()-start),'s',reasons.most_common(5),flush=True)


if __name__ == '__main__':
    main()

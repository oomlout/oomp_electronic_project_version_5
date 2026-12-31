"""Sequential offline processing of the audited intake, with resumable Git milestones."""
import argparse
from collections import Counter, deque
from contextlib import redirect_stderr, redirect_stdout
import os
from pathlib import Path
import re
import shutil
import sys
import time
import traceback

from boards.functional_blocks.catalogue.ledger.working import put
from boards.ingestion.collect.catalogue import ROOT, SITE, checksum, load, require
from boards.ingestion.collect.transfer import utc
from kicad_agents.work_queue import queue_lock
from .sync import INTERVAL, Sync
from .cleanup.working import clean
from boards.matching.component_records.working import FORMAT

OUT = ROOT / 'data_not_in_git/processing'
RESERVE = 5 * 2**30


def queue():
    path = SITE / 'ready_ids.txt'
    require(checksum(path) == load(SITE / 'audit.json')['handoff_sha256'], 'Changed intake handoff')
    ids = path.read_text(encoding='utf8').splitlines()
    records = [r for r in load(SITE / 'ledger.json').values() if r.get('status') == 'ingested']
    by_id = {r['id']: r for r in records}
    require(len(set(ids)) == len(ids) == len(records) and set(ids) == set(by_id),
            'Intake ledger and handoff disagree')
    require(len({r['key'] for r in records}) == len(records), 'Duplicate checkpoint keys')
    for row in records:
        require(re.fullmatch(r'oomp_project_github_[a-z0-9_]+', row['id'])
                and re.fullmatch('[a-f0-9]{12}', row['key']), 'Invalid intake identity')
    # Recovery has a separate production ledger including its unresolved cases.
    return [by_id[k] for k in ids if 'recovery' not in by_id[k]]


def log(message):
    line = f'[{utc()}] {message}'
    print(line, flush=True)
    with (OUT / 'progress.log').open('a', encoding='utf8') as stream:
        print(line, file=stream)


class LiveLog:
    """Keep the complete per-board log while forwarding stage output to the console."""
    def __init__(self, stream, console):
        self.stream = stream
        self.console = console

    def write(self, text):
        size = self.stream.write(text)
        if self.console is not None:
            self.console.write(text)
            self.console.flush()
        return size

    def flush(self):
        self.stream.flush()
        if self.console is not None:
            self.console.flush()

    def __getattr__(self, name):
        return getattr(self.stream, name)


def progress(name, total, counts, times):
    done = counts['ok'] + counts['error']
    remaining = total - done
    rate = ''
    if times and sum(times):
        average = sum(times) / len(times)
        hours, seconds = divmod(round(average * remaining), 3600)
        rate = (f' | {3600 / average:.1f} boards/h | estimated processing time left '
                f'{hours:d}h {seconds // 60:02d}m {seconds % 60:02d}s')
    return (f'{name} | {done:,}/{total:,} ({done / total:.1%}) | {remaining:,} left '
            f'| {counts["ok"]:,} passed | {counts["error"]:,} failed '
            f'| {counts["skipped"]:,} reused{rate}')


def process(row, receipt):
    from boards.ingestion.expansion.live_validation import validation_cli
    with validation_cli(row):
        if receipt is None:
            from boards.ingestion.legacy_recovery.production.working import prepare
            return prepare(row)
        from boards.ingestion.legacy_recovery.production.outputs import finish
        result = finish(row, receipt, proposals=False)
        require(not result['issues'], ' | '.join(result['issues']))
        return result


def current(row, saved, receipt):
    if saved.get('id') != row['id'] or saved.get('manifest') != row['manifest']:
        return False
    if receipt and saved.get('matches') != receipt['matches']:
        return False
    if saved['status'] != 'ok':
        return True
    board = ROOT / 'parts' / row['id']
    cad = board / 'oomp_normalized/oomp'
    try:
        if receipt is None:
            if checksum(cad / 'matches.json') != saved['matches']:
                return False
            if saved.get('component_format') == FORMAT:
                return True
            # Only reuse earlier checkpoints after a verified in-place export migration.
            proof = ROOT / 'data_not_in_git/component_rollout/receipts' / (row['id'] + '.json')
            if not proof.is_file() or load(proof).get('matches') != saved['matches']:
                return False
            from action_run_normalized_eagle import FileHashes, match_is_current
            return match_is_current(board, FileHashes())
        return (checksum(cad / 'validation.json') == saved['validation']
                and all((board / filename).is_file() for filename in ('README.md', 'README_AI.md')))
    except FileNotFoundError:
        return False


def execute(area, row, receipt, sync):
    record = dict(id=row['id'], key=row['key'], manifest=row['manifest'], phase=area.name,
                  started=utc(), sync=sync)
    if receipt:
        record['matches'] = receipt['matches']
    else:
        record['component_format'] = FORMAT
    start = time.monotonic()
    with (area / (row['key'] + '.log')).open('a', encoding='utf8', buffering=1) as stream:
        print(record, file=stream)
        with redirect_stdout(LiveLog(stream, sys.stdout)), redirect_stderr(LiveLog(stream, sys.stderr)):
            try:
                record.update(process(row, receipt), status='ok')
            except (Exception, SystemExit) as exc:
                traceback.print_exc()
                record.update(status='error', error=(str(exc) or type(exc).__name__)[-520:])
    record.update(finished=utc(), seconds=round(time.monotonic() - start, 2))
    put(area / (row['key'] + '.json'), record)
    return record


def index():
    from boards.build.matches.index.working import generate
    log('    Updating the matching coverage index')
    generate(ROOT)


class Paused(Exception):
    pass


def cleanup_only(rows, preview):
    """Maintain existing checkpoints without changing the processor's stop flag."""
    total = done = held = 0
    area = OUT / 'match'
    for row in rows:
        state = area / (row['key'] + '.json')
        if not state.is_file():
            continue
        try:
            record = load(state)
            require(record['id'] == row['id'] and record['key'] == row['key'], 'Checkpoint mismatch')
            result = clean(ROOT, area, record, preview=preview)
            if result is not None:
                total += result
                done += 1
                if done % 20 == 0 or done == 1:
                    print(f'    {done:,} verified | {total:,} scratch folders '
                          f'{"eligible" if preview else "removed"} | {row["id"]}', flush=True)
        except (ValueError, KeyError, OSError, RuntimeError) as exc:
            held += 1
            print(f'    Cleanup deferred for {row["id"]} | {exc}', flush=True)
    print(f'Cleanup | {done:,} boards | {held:,} deferred | {total:,} scratch folders '
          f'{"eligible" if preview else "removed"} | '
          f'{shutil.disk_usage(ROOT).free / 2**30:.2f} GiB free')
    return int(bool(held))


def phase(name, rows, args, stop):
    area = OUT / name
    area.mkdir(exist_ok=True)
    sync = None if args.no_sync else Sync(ROOT, area, log)
    counts = Counter()
    times = deque(maxlen=20)
    dirty = False
    passed = []
    log(f'{name.upper()} | {len(rows):,} eligible boards')
    for i, (row, receipt) in enumerate(rows, 1):
        if stop.exists():
            raise Paused('Stop requested')
        state = area / (row['key'] + '.json')
        saved = load(state) if state.is_file() else {}
        reused = current(row, saved, receipt) and (saved['status'] == 'ok' or not args.retry_failed)
        if reused:
            counts['skipped'] += 1
        else:
            if shutil.disk_usage(ROOT).free < RESERVE:
                raise Paused('Less than 5 GiB free. Free space before restarting.')
            if counts['skipped'] and counts['skipped'] == i - 1:
                log(progress(name, len(rows), counts, times))
            log(f'{name} {i:,}/{len(rows):,} | {row["id"]} | {len(rows)-i:,} after this board')
            log('    Verify sources, populate, convert and match' if receipt is None else
                '    Build linked CAD, documentation and MCP views')
            from .retention.lifecycle import keep_latest
            token = keep_latest.set(args.keep_scratch)
            try:
                saved = execute(area, row, receipt, sync is not None)
            finally:
                keep_latest.reset(token)
            detail = saved.get('error', saved.get('decisions', 'CAD and documentation verified'))
            log(f'    {saved["status"]} in {saved["seconds"]}s | {detail}')
            dirty = True
        counts[saved['status']] += 1
        if saved.get('seconds') and saved['status'] == 'ok':
            times.append(saved['seconds'])
        if not reused or i % 100 == 0 or i == len(rows):
            log(progress(name, len(rows), counts, times))
        if saved['status'] == 'ok':
            if name == 'match':
                passed.append((row, {'matches': saved['matches']}))
                if not args.keep_scratch:
                    try:
                        removed = clean(ROOT, area, saved)
                        if removed:
                            log(f'    Cleanup | removed {removed} scratch folders | '
                                f'{shutil.disk_usage(ROOT).free / 2**30:.2f} GiB free')
                    except (ValueError, KeyError, OSError, RuntimeError) as exc:
                        log(f'    Cleanup deferred for {row["id"]} | {exc}')
            if sync:
                sync.add(saved)
                if len(sync.todo) >= INTERVAL:
                    if dirty and not sync.last_attempt:
                        index()
                        dirty = False
                    sync.flush(stop)
    if stop.exists():
        raise Paused('Stop requested')
    if dirty or (sync and sync.todo):
        index()
    if sync:
        sync.flush(stop, final=True)
    pending = len(sync.todo) if sync else 0
    log(f'{name} | {counts["ok"]:,} passed, {counts["error"]:,} failed, '
        f'{counts["skipped"]:,} checkpoints reused, {pending:,} sync pending')
    return passed, bool(counts['error'] or pending)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dry-run', action='store_true', help='Show the queue without processing or syncing')
    parser.add_argument('--limit', type=int, help='Select only the first N boards in handoff order')
    parser.add_argument('--match-only', action='store_true', help='Stop after matching')
    parser.add_argument('--retry-failed', action='store_true', help='Revisit failed checkpoints')
    parser.add_argument('--no-sync', action='store_true', help='Keep this run local')
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--cleanup-only', action='store_true', help='Retire verified processing workspaces without production or Git')
    group.add_argument('--keep-scratch', action='store_true', help='Skip automatic cleanup')
    parser.add_argument('--stop', action='store_true', help='Stop the active processor after this board')
    args = parser.parse_args(argv)
    if args.limit is not None and args.limit < 1:
        parser.error('--limit must be positive')
    stop = OUT / 'stop'
    if args.stop:
        if args.dry_run:
            parser.error('--stop cannot be combined with --dry-run')
        put(stop, utc())
        print('Stop requested. Restart with the same command to resume.')
        return 0
    rows = queue()[:args.limit]
    print(f'{len(rows):,} boards | {dict(Counter(r["format"] for r in rows))} | '
          f'{shutil.disk_usage(ROOT).free / 2**30:.1f} GiB free')
    if args.cleanup_only:
        print('Cleanup preview' if args.dry_run else 'Cleaning verified matches only. No processing or Git.')
        with queue_lock(OUT), queue_lock(ROOT / 'data_not_in_git/make_all'):
            return cleanup_only(rows, args.dry_run)
    print('Matching only' if args.match_only else 'Matching first, then linked CAD, documentation and MCP')
    print('Git disabled' if args.no_sync else
          f'Visible staged sync to origin/main every {INTERVAL} successful boards per pass and at pass end')
    print(f'Logs and checkpoints in {OUT}')
    for fmt, env in [('kicad', 'KICAD_STABLE_CLI'), ('eagle', 'KICAD_IMPORT_CLI')]:
        if any(r['format'] == fmt for r in rows):
            require(Path(os.getenv(env, '')).is_file(), f'Check {env} before starting')
            print(f'    {fmt} | {os.environ[env]}')
    if args.dry_run:
        print('Preview only. No processing or Git actions.')
        for row in rows[:3]:
            print('    ' + row['id'])
        return 0
    with queue_lock(OUT), queue_lock(ROOT / 'data_not_in_git/make_all'), queue_lock(SITE):
        stop.unlink(missing_ok=True)
        try:
            passed, issues = phase('match', [(r, None) for r in rows], args, stop)
            if not args.match_only:
                _, more = phase('build', passed, args, stop)
                issues |= more
            if issues:
                log('Check failed boards or pending syncs. Use --retry-failed to retry board errors.')
            return int(issues)
        except (Paused, KeyboardInterrupt) as exc:
            log(f'Paused. {exc or "Interrupted"} Restart with the same command to resume.')
            return 130


if __name__ == '__main__':
    raise SystemExit(main())

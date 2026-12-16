"""A resumable, weighted queue of dependency-ordered board jobs."""
import contextlib
import hashlib
from graphlib import TopologicalSorter
import json
import os
from pathlib import Path
import random
import sys
import threading
import time


def save_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + '.tmp')
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
    temporary.replace(path)


def load_json(path, default=None):
    return json.loads(path.read_text(encoding='utf-8')) if path.is_file() else default


def progress(message, *, indent=0, stream=None):
    lines = str(message).splitlines() or ['']
    for line in lines:
        print(f"{' ' * indent}[{time.strftime('%H:%M:%S')}] {line}", file=stream, flush=True)


class _IndentedStream:
    """Indent each line, including messages written in several print calls."""
    def __init__(self, stream, indent):
        self.stream = stream
        self.prefix = ' ' * indent
        self.line_start = True

    def write(self, text):
        for part in text.splitlines(keepends=True):
            if self.line_start:
                self.stream.write(self.prefix)
            self.stream.write(part)
            self.line_start = part.endswith('\n')
        return len(text)

    def __getattr__(self, name):
        return getattr(self.stream, name)


@contextlib.contextmanager
def activity(message, *, indent=0):
    """Keep slow preparation steps and external renderers visible in the console."""
    started = time.monotonic()
    finished = threading.Event()
    stream = sys.stdout

    def heartbeat():
        while not finished.wait(30):
            progress(f'Still running ({time.monotonic() - started:.0f}s): {message}', indent=indent, stream=stream)

    progress(message, indent=indent, stream=stream)
    worker = threading.Thread(target=heartbeat, daemon=True)
    worker.start()
    try:
        yield
    finally:
        finished.set()
        worker.join()


def print_checkpoint_status(cache, filter_text=''):
    counts = {}
    last = []
    workbooks = 0
    for path in cache.glob('*/jobs.json'):
        board = path.parent.name
        if filter_text not in board:
            continue
        workbooks += 1
        for stage, record in load_json(path).items():
            counts.setdefault(stage, 0)
            if 'inputs' in record and 'completed_at' in record:
                counts[stage] += 1
                last.append((record['completed_at'], board, stage))
    progress(f'Saved checkpoints across {workbooks} workbooks (all runs)')
    for stage, count in sorted(counts.items()):
        print(f'  {stage:<12} {count} complete')
    recent = sorted(last, reverse=True)
    for timestamp, board, stage in recent[:3]:
        when = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(timestamp))
        print(f'  {when} | {board} | {stage}')
    for timestamp, board, stage in recent:
        if stage == 'blender':
            when = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(timestamp))
            base = Path('parts') / board
            if (base / 'oomp_normalized').is_dir():
                base /= 'oomp_normalized/presentation'
            print(f'Latest studio render checkpoint: {when} | {base.as_posix()}/images/pcb_studio.png')
            break


@contextlib.contextmanager
def queue_lock(cache, *, wait=False):
    """The OS releases the lock even if a worker is killed."""
    cache.mkdir(parents=True, exist_ok=True)
    with (cache / 'worker.lock').open('a+b') as lock:
        lock.seek(0)
        try:
            if os.name == 'nt':
                import errno
                import msvcrt
                while True:
                    try:
                        msvcrt.locking(lock.fileno(), msvcrt.LK_LOCK if wait else msvcrt.LK_NBLCK, 1)
                        break
                    except OSError as error:
                        # LK_LOCK gives up after ten seconds, even for a waiting caller.
                        if not wait or error.errno not in (errno.EACCES, errno.EDEADLK):
                            raise
            else:
                import fcntl
                fcntl.flock(lock, fcntl.LOCK_EX if wait else fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as error:
            raise RuntimeError('Another workbook queue is active in this checkout') from error
        yield


class FileHashes:
    def __init__(self):
        self.known = {}

    def get(self, path):
        path = Path(path)
        if not path.is_file():
            return None
        info = path.stat()
        key = (path, info.st_mtime_ns, info.st_size, info.st_ctime_ns)
        if key not in self.known:
            with path.open('rb') as stream:
                self.known[key] = hashlib.file_digest(stream, 'sha256').hexdigest()
        return self.known[key]


STAGE_DESCRIPTIONS = {
    'extract': 'Reading PCB and schematic files and checking connectivity',
    'match': 'Matching extracted components against the OOMP catalogue',
    'docs': 'Building the board explorer, documentation and drawings',
    'images': 'Rendering board image views',
    'ibom': 'Generating the interactive bill of materials',
    'production': 'Converting the KiCad design and generating production files',
    'assembly': 'Placing approved component models on the board',
    'blender': 'Rendering the studio image',
    'manifest': 'Updating the board output manifest',
}


def _stage_result_details(name, board, cache):
    """Summarise saved results without making reporting part of stage success."""
    try:
        if name == 'extract':
            result = load_json(cache / board.name / 'extracted.json', {})
            if 'pcb_footprint_count' in result and 'schematic_symbol_count' in result:
                return (f"Found {result['pcb_footprint_count']} PCB footprints and "
                        f"{result['schematic_symbol_count']} schematic symbols")
        elif name == 'match':
            result = load_json(board / 'data/generated_data/project.json', {}).get('summary', {})
            if all(key in result for key in ('matched_component_count', 'unmatched_physical_component_count',
                                             'non_physical_symbol_count')):
                return (f"Results: {result['matched_component_count']} matched, "
                        f"{result['unmatched_physical_component_count']} unmatched or ambiguous, "
                        f"{result['non_physical_symbol_count']} non-physical")
    except (OSError, ValueError, TypeError, AttributeError):
        pass
    return None


class MissingPrerequisite(Exception):
    """A board cannot enter the queue until its source inputs are available."""


def run_queue(boards, stages, cache, *, seed, minutes=None, force=(), replay=None, clock=time.monotonic,
              on_result=None):
    """Stage objects supply dependencies, input fingerprints, output files and execution."""
    started = clock()
    rng = random.Random(seed)
    cache.mkdir(parents=True, exist_ok=True)
    state = {board.name: load_json(cache / board.name / 'jobs.json', {}) for board in boards}
    pending = {(board.name, name) for board in boards for name in stages}
    total = len(pending)
    progress(f'{len(boards)} workbooks | {total} jobs | stages: {", ".join(stages)}')
    paths = {board.name: board for board in boards}
    complete = set()
    failed = set()
    report = {'seed': seed, 'jobs': [], 'failures': [], 'skipped': [], 'projects': len(boards)}
    skipped = set()
    now = time.time()
    last_edit = {}
    for directory in boards:
        sources = [directory/'working.yaml', directory/'data/kicad_file.kicad_pcb', directory/'data/kicad_file.kicad_sch',
                   directory/'oomp_normalized/original_converted/working.kicad_pcb',
                   directory/'oomp_normalized/original_converted/working.kicad_sch']
        last_edit[directory.name] = max((p.stat().st_mtime for p in sources if p.is_file()), default=0)
    for board, name in sorted(pending):
        state.setdefault(board, {}).setdefault(name, {'waiting_since': now})
    for board in boards:
        if not (cache / board.name / "jobs.json").exists():
            save_json(cache / board.name / "jobs.json", state[board.name])
    files = FileHashes()
    last_board = None

    if replay is None:
        def board_priority(board):
            weights = []
            for name in stages:
                record = state[board][name]
                age_days = max(0, now - record.get('waiting_since', now)) / 86400
                weight = 3 if 'inputs' not in record else 1
                if last_edit[board] > record.get('completed_at', now):
                    weight = 4
                weights.append(weight + age_days)
            return rng.expovariate(max(weights, default=1))

        board_order = sorted(sorted(paths), key=board_priority)
        stage_order = tuple(TopologicalSorter({name: stage.dependencies for name, stage in stages.items()}).static_order())
        jobs = ((board, name) for board in board_order for name in stage_order)
    else:
        jobs = ((job['project'], job['stage']) for job in replay)

    for board, name in jobs:
        if board in skipped:
            continue
        if minutes is not None and clock() - started >= minutes * 60:
            break
        if (board, name) not in pending or not all((board, dep) in complete for dep in stages[name].dependencies):
            if replay is not None:
                raise ValueError(f'Replay dependency or selection differs for {board} {name}')
            continue
        pending.remove((board, name))
        stage = stages[name]
        directory = paths[board]
        record = state[board][name]
        record.pop('skipped', None)
        event = {'project': board, 'stage': name}
        if board != last_board:
            progress(f'Board: {board}')
            last_board = board
        label = f'[{len(report["jobs"]) + 1}/{total}] {name}'
        job_started = time.monotonic()
        progress(f'{label} | checking checkpoint', indent=4)
        try:
            inputs = stage.inputs(directory, files)
            old = record.get('inputs', {})
            reasons = sorted(k for k in set(inputs) | set(old) if old.get(k) != inputs.get(k))
            try:
                missing = [p.name for p in stage.outputs(directory) if not p.is_file()]
            except (json.JSONDecodeError, KeyError):
                missing = ['invalid generated manifest']
            if reasons or missing or name in force or 'inputs' not in record:
                event['reason'] = (['first run or retry'] if not old else
                                   [Path(label).name for label in reasons] or missing or ['requested rebuild'])
                record.pop('inputs', None)
                save_json(cache / board / "jobs.json", state[board])
                reasons = event['reason']
                detail = ', '.join(reasons[:3])
                if len(reasons) > 3:
                    detail += f' (+{len(reasons) - 3} more)'
                if name in STAGE_DESCRIPTIONS:
                    progress(STAGE_DESCRIPTIONS[name], indent=8)
                with activity(f'Running: {detail}', indent=8):
                    with contextlib.redirect_stdout(_IndentedStream(sys.stdout, 8)), \
                         contextlib.redirect_stderr(_IndentedStream(sys.stderr, 8)):
                        stage.execute(directory)
                outputs = stage.outputs(directory)
                missing = [str(p) for p in outputs if not p.is_file()]
                if missing:
                    raise RuntimeError('Missing stage output: ' + ', '.join(missing[:3]))
                record.update(inputs=inputs, waiting_since=now, completed_at=time.time())
                record.pop('error', None)
                record.pop('failed_at', None)
                save_json(cache / board / "jobs.json", state[board])
                event['status'] = 'ran'
                summary = None if name == 'match' and on_result else _stage_result_details(name, directory, cache)
                if summary:
                    progress(summary, indent=8)
                progress(f'Completed in {time.monotonic() - job_started:.1f}s', indent=8)
                if name in ('images', 'blender'):
                    for output in outputs:
                        progress(f'Saved {output}', indent=8)
            else:
                event['status'] = 'current'
                progress('Already current, reused', indent=8)
            complete.add((board, name))
        except MissingPrerequisite as error:
            skipped.add(board)
            pending.difference_update((board, stage) for stage in stages)
            record.pop('error', None)
            record.pop('failed_at', None)
            record.pop('inputs', None)
            record['skipped'] = str(error)
            save_json(cache / board / "jobs.json", state[board])
            event.update(status='skipped', reason=[str(error)])
            report['skipped'].append(event.copy())
            progress(f'Skipped board | {error}', indent=8)
        except Exception as error:
            record.pop('inputs', None)
            record.update(error=str(error), failed_at=time.time())
            save_json(cache / board / "jobs.json", state[board])
            event.update(status='failed', error=str(error))
            report['failures'].append(event.copy())
            failed.add((board, name))
            progress(f'Failed after {time.monotonic() - job_started:.1f}s: {error}', indent=8)
        report['jobs'].append(event)
        if on_result is not None and board not in skipped:
            on_result(directory, event, record)
    report['pending'] = len(pending)
    blocked = set(failed)
    for _ in stages:
        blocked.update((board, name) for board, name in pending
                       if any((board, dep) in blocked for dep in stages[name].dependencies))
    report['blocked'] = [{'project': board, 'stage': name} for board, name in sorted(blocked - failed)]
    return report

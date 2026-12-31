"""Reclaim successful match scratch space without invalidating workbook readers."""
import hashlib
from pathlib import Path
import re
import stat

from boards.functional_blocks.catalogue.ledger.working import put
from boards.ingestion.collect.catalogue import load, require
from kicad_agents.work_queue import queue_lock


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def regular(path):
    info = path.lstat()
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and
            path.resolve(strict=True) == path.absolute(), f'Indirect or shared file {path}')
    return info


def identify(board, log_path, record):
    """Use only the successful extract + match run recorded for this checkpoint."""
    scratch = board / 'data_not_in_git'
    normalized = board / 'oomp_normalized'
    published = load(scratch / 'published_sha256.json')
    report = normalized / 'oomp/matches.json'
    require(record['matches'] == published['oomp']['matches.json'] == digest(report), 'Match report changed')
    matches = load(report)
    for name in ('part_counts.json', 'unmatched_parts.json'):
        require(digest(normalized / 'presentation' / name) == published['presentation'][name],
                'Published report changed: ' + name)
    pcb = normalized / 'original_converted/working.kicad_pcb'
    require(matches['pcb_sha256'] == digest(pcb) == published['original_converted'][pcb.name],
            'Converted PCB changed')
    log = log_path.read_text(encoding='utf8', errors='replace')
    require(record['started'] in log, 'Checkpoint absent from board log')
    entries = log.rsplit(record['started'], 1)[1].splitlines()
    for line in reversed(entries):
        if 'Working files: ' not in line:
            continue
        run = Path(line.split('Working files: ', 1)[1].strip())
        require(run.parent == scratch and re.fullmatch(r'run-[a-z0-9_]{8}', run.name)
                and run.resolve(strict=True) == run, 'Unexpected run path')
        result = run / 'build_result.json'
        if not result.exists():
            continue
        info = load(result)
        require(not any(info[k] for k in ('failures', 'pending', 'blocked', 'skipped')) and
                [(j['stage'], j['status']) for j in info['jobs']] == [('extract', 'ran'), ('match', 'ran')],
                'Not a successful match-only run')
        cache = run / 'cache/workbook'
        jobs = load(cache / 'jobs.json')
        require(set(jobs) == {'match', 'extract'} and all(j.get('completed_at') for j in jobs.values()),
                'Unexpected or incomplete stage history')
        data = run / 'workbook/data'
        generated = data / 'generated_data'
        extracted = cache / 'extracted.json'
        sources = {
            generated / 'project.json': matches['analysis_sha256'],
            extracted: jobs['match']['inputs'][str(extracted)],
            data / 'kicad_file.kicad_pcb': matches['pcb_sha256'],
        }
        for path, expected in sources.items():
            regular(path)
            require(digest(path) == expected, 'Changed workbook input: ' + path.name)
        return run
    raise ValueError('No owned match run found')


def trim_staging(run, preview=False):
    """Publish uses rename, leaving empty staging directories. Never remove a backup."""
    removed = 0
    for name in ('publish/oomp', 'publish/presentation', 'publish', 'previous'):
        folder = run / name
        try:
            if folder.resolve(strict=True) == folder and not any(folder.iterdir()):
                if not preview:
                    folder.rmdir()
                removed += 1
        except OSError:
            continue
    return removed


def clean(root, area, record, *, preview=False):
    """Return the count of retired folders, or None when already handled."""
    if record.get('status') != 'ok' or record.get('phase') != 'match':
        return None
    key, name = record['key'], record['id']
    require(re.fullmatch('[a-f0-9]{12}', key) and re.fullmatch('oomp_project_github_[a-z0-9_]+', name),
            'Invalid checkpoint identity')
    receipt = area.parent / 'cleanup' / (key + '.json')
    board = root / 'parts' / name
    scratch = board / 'data_not_in_git'
    require(scratch.is_dir() and scratch.resolve(strict=True) == scratch, 'Missing or indirect scratch folder')
    with queue_lock(scratch):
        require(load(area / (key + '.json')) == record, 'Checkpoint changed')
        state = scratch/'analysis/checkpoint.json'
        if state.is_file() and digest(board/'oomp_normalized/oomp/matches.json') == record['matches']:
            saved = load(state)
            if saved['analysis'] == load(board/'oomp_normalized/oomp/matches.json')['analysis_sha256']:
                return None  # The publisher already removed the workspace.
        if (board/'oomp_normalized/oomp/matches.json').is_file():
            from ..retention.working import GEN, STORE, published, retire
            from ..retention.checkpoint import compact
            require(digest(board/'oomp_normalized/oomp/matches.json') == record['matches'], 'Match report changed')
            main = published(board)
            if (main/GEN/'generated_manifest.json').is_file() and main.name != STORE:
                results = retire(board,main,preview)
                released = compact(board,main,preview)
                count = len(results['removed'])+1
                if not preview:
                    put(receipt, dict(id=name, finished=record['finished'], run=main.name,
                                      matches=record['matches'], removed_runs=count,
                                      bytes=released+sum(results['removed'].values()),held=results['held']))
                return count
        if receipt.is_file() and load(receipt).get('finished') == record['finished']:
            return None
        run = identify(board, area / (key + '.log'), record)
        removed = trim_staging(run, preview)
        if not preview:
            put(receipt, dict(id=name, finished=record['finished'], run=run.name,
                              matches=record['matches'], removed_empty=removed))
        return removed

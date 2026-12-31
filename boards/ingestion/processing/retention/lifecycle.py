"""Called only inside the normalized runner's per-board lock."""
from pathlib import Path
import tempfile
from contextvars import ContextVar

from kicad_agents.work_queue import progress, load_json, save_json
from .checkpoint import compact
from .working import (RUN, STORE, direct, erase, inventory, owned,
                      published, retire, scratch_for, require, save_notes)

keep_latest = ContextVar('keep_latest', default=False)

def warning(error):
    progress(f'Scratch cleanup deferred | {error}', indent=8)


def settle(board, scratch, *, takeover=False):
    if not any(scratch.glob('run-*')) or not (board/'oomp_normalized/oomp/matches.json').is_file():
        return None
    try:
        main = published(board)
        results = retire(board,main)
        if results['removed']:
            progress(f"Removed {len(results['removed'])} superseded workspaces",indent=8)
        if main.name not in (STORE,'run-generate') and (takeover or not keep_latest.get()):
            compact(board,main)
            main = scratch/STORE
        return main
    except (OSError,ValueError,KeyError,TypeError) as exc:
        warning(exc)
        return None


def start(board, scratch):
    """A new attempt owns scratch immediately. Never wait for its result to evict a failure."""
    if board.parent.name != 'parts' or not board.name.startswith('oomp_project_'):
        return Path(tempfile.mkdtemp(prefix='run-',dir=scratch))
    require(scratch_for(board) == scratch, 'Wrong scratch folder')
    main = settle(board,scratch,takeover=True)
    for old in scratch.glob('run-*'):
        if not RUN.fullmatch(old.name) or old == main or old.name == 'run-generate':
            continue
        if main is None and (board/'oomp_normalized/oomp/matches.json').exists():
            continue
        try:
            direct(old)
            marker = load_json(old/'.processing')
            owned(old)
            items = inventory(old)
            if marker is None:
                # Before the ownership marker was introduced, a conversion could
                # leave an empty stage or a failed extraction with a job record.
                require(not items[1] or (main is None and load_json(
                    old/'build_result.json',{}).get('failures')), 'Unmarked workspace')
            else:
                require(marker == {'board':board.name,'run':old.name}, 'Unknown scratch owner')
            save_notes(old,items)
            erase(items)
            progress(f'Removed superseded attempt {old.name}',indent=8)
        except (OSError,ValueError,KeyError,TypeError) as exc:
            warning(exc)
    run = Path(tempfile.mkdtemp(prefix='run-',dir=scratch))
    save_json(run/'.processing',dict(board=board.name,run=run.name))
    return run


def finish(board, run, mode):
    if not (run/'.processing').is_file() or (keep_latest.get() and mode == 'match'):
        return
    try:
        require(run.parent == scratch_for(board) and RUN.fullmatch(run.name), 'Invalid workspace')
        if mode in ('convert','readme'):
            owned(run)
            size = erase(inventory(run))
        else:
            size = compact(board,run)
            if mode == 'full':
                from boards.ingestion.publish.resume.working import full_inputs
                from kicad_agents.work_queue import FileHashes
                target = run.parent/STORE
                state = load_json(target/'checkpoint.json')
                state['full_inputs'] = full_inputs(target/'workbook', FileHashes())
                save_json(target/'checkpoint.json',state)
        progress(f'Removed processing workspace | {size / 2**20:.1f} MiB released',indent=8)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        warning(exc)

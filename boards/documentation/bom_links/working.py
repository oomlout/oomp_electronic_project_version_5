"""Update old Pages links in managed board READMEs during an in-flight upgrade."""
from datetime import datetime, timezone
from hashlib import sha256
import os
from pathlib import Path
import re
from tempfile import NamedTemporaryFile
import time

from kicad_agents.normalized_readme import github_viewer_links
from kicad_agents.work_queue import load_json, queue_lock, save_json
from project_config import PAGES_URL, ROOT


def update(board):
    path = board/'README.md'
    if not path.is_file() or PAGES_URL.encode() not in path.read_bytes():
        return 'current'
    scratch = board/'data_not_in_git'
    if path.resolve() != path or scratch.resolve() != scratch:
        raise ValueError('Indirect board path')
    ledger = scratch/'published_sha256.json'
    with queue_lock(scratch):
        original = path.read_bytes()
        body = github_viewer_links(original.decode('utf8'),board.name,board/'oomp_normalized/presentation').encode('utf8')
        if original == body:
            return 'current'
        state = load_json(ledger,{})
        if state.get('README.md') != sha256(original).hexdigest():
            return 'preserved local edits'
        cfg = board.parents[1]/'config/part_details'/board.name
        for source in (cfg/'working.yaml',cfg/'original/source_manifest.yaml'):
            if not source.read_bytes():
                raise ValueError(f'Empty definition {source}')
        with NamedTemporaryFile(dir=scratch,delete=False) as stage:
            stage.write(body)
        temp = Path(stage.name)
        try:
            if path.read_bytes() != original or state != load_json(ledger,{}):
                raise RuntimeError('Concurrent publication')
            temp.replace(path)
            state['README.md'] = sha256(body).hexdigest()
            save_json(ledger,state)
        finally:
            temp.unlink(missing_ok=True)
    return 'updated'


def follow(root):
    """Watch published build receipts until the current processing lock is released."""
    area = root/'data_not_in_git/processing'
    seen = {}
    print('Checking completed boards for GitHub explorer and BOM links',flush=True)
    while True:
        try:
            with queue_lock(area):
                active = False
        except RuntimeError:
            active = True
        for entry in os.scandir(area/'build'):
            if not re.fullmatch(r'[a-f0-9]{12}\.json',entry.name):
                continue
            stamp = entry.stat().st_mtime_ns
            if seen.get(entry.name) == stamp:
                continue
            try:
                record = load_json(Path(entry.path))
                name = record['id']
                if (record.get('phase')!='build' or record.get('key')+'.json' != entry.name
                        or not re.fullmatch(r'oomp_project_github_[a-z0-9_]+',name)):
                    raise ValueError('Unexpected build receipt')
                status = update(root/'parts'/name)
                seen[entry.name] = stamp
            except (OSError, RuntimeError, ValueError, TypeError, KeyError) as exc:
                name, status = entry.name, f'deferred {exc}'
            if status != 'current':
                print(datetime.now(timezone.utc).isoformat(), name, status,flush=True)
        if not active:
            print('Processor stopped. Final link pass finished.',flush=True)
            return
        time.sleep(10)


if __name__ == '__main__':
    follow(ROOT)

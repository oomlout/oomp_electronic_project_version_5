"""Undo Windows scratch compression in place and verify every byte."""
import ctypes
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import time

from project_config import ROOT
from kicad_agents.work_queue import queue_lock
from boards.ingestion.processing.cleanup.working import regular, digest

AREA = ROOT / 'data_not_in_git/component_rollout'


def scratch(row):
    if not re.fullmatch('oomp_project_github_[a-z0-9_]+', row['id']):
        raise ValueError('Unexpected board name')
    base = ROOT / 'data_not_in_git/next_catalogue' if row.get('staged') else ROOT
    folder = base / 'parts' / row['id'] / 'data_not_in_git'
    if folder.resolve(strict=True) != folder:
        raise ValueError('Indirect board scratch')
    return folder


def compressed(path):
    if path.stat().st_file_attributes & 2048:
        return True
    size = ctypes.windll.kernel32.GetCompressedFileSizeW
    size.restype = ctypes.c_ulong
    high = ctypes.c_ulong()
    low = size(str(path), ctypes.byref(high))
    if low == 0xffffffff:
        raise ctypes.WinError()
    return ((high.value << 32) + low) < path.stat().st_size


def native(path):
    import msvcrt
    kernel = ctypes.WinDLL('kernel32', use_last_error=True)
    with path.open('r+b') as stream:
        handle = ctypes.c_void_p(msvcrt.get_osfhandle(stream.fileno()))
        mode, count = ctypes.c_ushort(0), ctypes.c_ulong()
        if not kernel.DeviceIoControl(handle, 0x9c040, ctypes.byref(mode), 2,
                                      None, 0, ctypes.byref(count), None):
            raise ctypes.WinError(ctypes.get_last_error())


def apply(row, reserve):
    folder = scratch(row)
    paths = []
    with queue_lock(folder):
        for name, length, used in row['compressed']:
            path = folder / name
            if not path.is_relative_to(folder) or '..' in path.parts or not path.relative_to(folder).parts[0].startswith('run-'):
                raise ValueError('Outside a run directory')
            if regular(path).st_size != length:
                raise ValueError('Size changed: ' + name)
            if compressed(path):
                paths.append(path)
        if not paths:
            return {}
        if shutil.disk_usage(ROOT).free < reserve + sum(p.stat().st_size for p in paths):
            return None
        hashes = {p: digest(p) for p in paths}
        exe = []
        for p in paths:
            if p.stat().st_file_attributes & 2048:
                native(p)
            else:
                exe.append(str(p.relative_to(folder)))
        if exe:
            subprocess.run([str(Path(os.environ['SystemRoot'])/'System32/compact.exe'), '/U', '/EXE', '/Q', *exe],
                           cwd=folder, check=True, capture_output=True, stdin=subprocess.DEVNULL,
                           creationflags=subprocess.CREATE_NO_WINDOW)
        for path, sha in hashes.items():
            if compressed(path) or digest(path) != sha:
                raise ValueError('Verification failed: ' + str(path))
        return {str(p.relative_to(folder)): h for p,h in hashes.items()}


def main(reserve):
    rows = json.loads((AREA/'plan.json').read_bytes())
    changed = held = failed = 0
    with queue_lock(AREA/'uncompress'), (AREA/'decompression.jsonl').open('a', encoding='utf8', buffering=1) as fp:
        for row in rows:
            if not row['compressed']:
                continue
            try:
                result = apply(row, reserve)
                if result is None:
                    held += 1
                elif result:
                    print(json.dumps(dict(id=row['id'], files=result, time=time.time())),file=fp)
                    changed += 1
                    if changed % 50 == 0 or changed == 1:
                        print(changed, 'boards restored', round(shutil.disk_usage(ROOT).free/2**30,2), 'GiB free',flush=True)
            except Exception as exc:
                print('DEFER', row['id'], repr(exc),flush=True)
                failed += 1
    print(dict(changed=changed, held=held, failed=failed))


if __name__ == '__main__':
    import sys
    main(int(sys.argv[1])*2**30)

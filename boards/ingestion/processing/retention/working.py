"""Retire generated scratch under the board lock. Never follow filesystem links."""
import os
from pathlib import Path
import re
import shutil
import stat

from boards.ingestion.processing.cleanup.working import digest
from kicad_agents.work_queue import load_json

RUN = re.compile('run-[a-z0-9_]{8}')
GEN = Path('workbook/data/generated_data')
PROJECT = GEN/'project.json'
STORE = 'analysis'
OWNER = 'kicad_agents.kicad_processing_agent'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def direct(path):
    require(path.resolve(strict=True) == path.absolute() and
            not getattr(path.lstat(), 'st_file_attributes', 0) & 1024, f'Indirect path {path}')
    return path


def scratch_for(board):
    require(board.parent.name == 'parts' and re.fullmatch('oomp_project_[a-z0-9_]+', board.name),
            'Unexpected project folder')
    return direct(board/'data_not_in_git')


def inventory(root, cutoff=None):
    """Validate before deleting. Only unlink the entries inspected, never a new child."""
    direct(root)
    todo = [str(root)]
    dirs, files, size = [], [], 0
    while todo:
        folder = todo.pop()
        dirs.append(folder)
        with os.scandir(folder) as entries:
            for entry in entries:
                info = entry.stat(follow_symlinks=False)
                if getattr(info, 'st_file_attributes', 0) & 1024 or stat.S_ISLNK(info.st_mode):
                    raise ValueError('Indirect entry '+entry.path)
                if stat.S_ISDIR(info.st_mode):
                    todo.append(entry.path)
                    continue
                if not stat.S_ISREG(info.st_mode) or info.st_nlink > 1:
                    raise ValueError('Shared or special file '+entry.path)
                if cutoff is not None and info.st_mtime_ns > cutoff and entry.path != str(root/'previous/README.md'):
                    raise ValueError('Later edit '+entry.path)
                if entry.name in ('rollout-pending.json','project_style_override.yaml'):
                    raise ValueError('Review material '+entry.path)
                files.append(entry.path)
                size += info.st_size
    return dirs, files, size


def erase(items, preview=False):
    dirs, files, size = items
    if not preview:
        direct(Path(dirs[0]))
        for path in files:
            os.unlink(path)
        for path in reversed(dirs):
            os.rmdir(path)
    return size


def keep_assembly(scratch, run):
    """Preserve the renderer's GLB and coverage together, outside processing scratch."""
    dest = scratch/'render-assembly'
    if (dest/'cache/workbook/assembly.glb').is_file():
        dest = scratch/('render-assembly-'+digest(direct(run/'cache/workbook/assembly.glb'))[:16])
    dest.mkdir(exist_ok=True)
    direct(dest)
    for relative in ('cache/workbook/assembly.glb','workbook/data/blender/coverage.json'):
        source, target = direct(run/relative), dest/relative
        for parent in reversed(target.relative_to(dest).parents):
            (dest/parent).mkdir(exist_ok=True)
            direct(dest/parent)
        if not target.exists():
            with source.open('rb') as src, target.open('xb') as out:
                shutil.copyfileobj(src,out)
        require(digest(direct(target)) == digest(source), 'Existing assembly differs')


def candidates(scratch, ledger):
    """An unpublished attempt can have exactly the same project bytes as the main one."""
    paths = [scratch/STORE/PROJECT, *scratch.glob('run-*/'+PROJECT.as_posix())]
    main = ledger.get('analysis_run')
    return sorted((p for p in paths if p.is_file() and
                   (p.parents[3].name == main or not (p.parents[3]/'.processing').exists())),
                  key=lambda p:(p.parents[3].name == main,p.stat().st_mtime_ns),reverse=True)


def published(board):
    scratch = scratch_for(board)
    norm = board/'oomp_normalized'
    report = norm/'oomp/matches.json'
    ledger = load_json(scratch/'published_sha256.json', {})
    expected = ledger.get('oomp', {}).get('matches.json')
    require(expected and digest(direct(report)) == expected, 'Unverified publication')
    sha = load_json(report)['analysis_sha256']
    for p in candidates(scratch,ledger):
        if p.is_file() and digest(direct(p)) == sha:
            return p.parents[3]
    raise ValueError('Changed workbook or missing current analysis')


def interrupted_copy(run):
    """A stopped preparation can predate the manifest and even the first extraction."""
    data = run/'workbook/data'
    norm = run.parents[1]/'oomp_normalized'
    if not data.is_dir() or (data/'generated_data').exists():
        return False
    names = ['kicad_file.'+ext for ext in ('kicad_pcb','kicad_sch','kicad_pro')]
    if set(os.listdir(data)) == set(names):
        return all(digest(data/name)==digest(norm/'original_converted'/name.replace('kicad_file','working'))
                   for name in names)
    error = load_json(run/'cache/workbook/jobs.json.tmp',{}).get('extract',{}).get('error','')
    return (run.name in error and all(digest(data/('source_eagle.'+ext))==
            digest(norm/'original'/('working.'+ext)) for ext in ('brd','sch')))


def duplicate_conversion(run):
    """An interrupted import can still contain the unconverted original PCB."""
    stage = run/'publish/original_converted'
    if not stage.is_dir() or set(os.listdir(run/'publish')) != {'original_converted'}:
        return False
    paths = inventory(stage)[1]
    if not paths:
        return True
    norm = run.parents[1]/'oomp_normalized'
    pcb = norm/'original_converted/working.kicad_pcb'
    if not pcb.is_file() or not (stage/pcb.name).is_file():
        return False
    known = {digest(p) for folder in ('original','original_converted')
             for p in (norm/folder).rglob('*') if p.is_file()}
    return all(digest(Path(p)) in known or Path(p)==stage/'~working.kicad_pro.lck' for p in paths)


def owned(run):
    """Recognize older converter, match and generator workspaces only."""
    require(RUN.fullmatch(run.name), 'Unexpected run')
    direct(run)
    top = set(os.listdir(run))
    require(top <= {'workbook','cache','publish','previous','match_report.json','build_result.json',
                    'sources.json','studio.blend','.processing'}, 'Unknown scratch content')
    require(not (run/'studio.blend').exists(), 'Unpublished scene')
    if 'workbook' in top:
        g = run/GEN
        jobs = load_json(run/'cache/workbook/jobs.json',{})
        require(load_json(g/'generated_manifest.json', {}).get('generated_by') == OWNER or '.processing' in top
                or ('extract' in jobs and str(run/'workbook/data/kicad_file.kicad_pcb') in
                    jobs['extract'].get('inputs', {})) or interrupted_copy(run),
                'Unrecognized workbook')
        require(set(os.listdir(run/'workbook')) <=
                {'working.yaml','data','images','README.md','board_explorer.html','web.yaml'}, 'Unknown workbook files')
    else:
        require('.processing' in top or 'publish' in top and 'previous' in top
                or (top == {'publish'} and duplicate_conversion(run)),
                'Incomplete staging')
    for stage in ('previous','publish'):
        if stage in top:
            require(set(os.listdir(run/stage)) <= {'README.md','oomp','presentation','original_converted'},
                    'Unknown staging files')


def save_notes(run, items):
    """Save distinct review notes byte for byte, independent of build retention."""
    for filename in items[1]:
        if not filename.endswith(('COMPONENT_REVIEW.md','match_overrides.yaml')) and filename != str(run/'previous/README.md'):
            continue
        path = Path(filename)
        if path.name == 'match_overrides.yaml':
            import yaml
            try:
                values = yaml.safe_load(path.read_bytes()) or {}
            except yaml.YAMLError:
                values = None
            if isinstance(values, dict) and not any(v for k,v in values.items() if k!='help'):
                continue
        dest = run.parent/'review_notes'
        dest.mkdir(exist_ok=True)
        direct(dest)
        sha = digest(path)
        target = dest/(sha+'-'+path.name)
        if not target.exists():
            with target.open('xb') as stream:
                stream.write(path.read_bytes())
        require(digest(direct(target)) == sha,'Review copy differs')


def retire(board, current, preview=False):
    """Caller holds the board lock and has established the main workbook."""
    scratch = scratch_for(board)
    require(current.parent == scratch and (current.name == STORE or RUN.fullmatch(current.name)), 'Invalid main')
    direct(current)
    cutoff = (current/PROJECT).stat().st_mtime_ns
    state = load_json(scratch/'render_state.json', {})
    protected = state.get('assembly_path','').split('/')[0]
    removed, held = {}, {}
    for path in scratch.glob('run-*'):
        if path == current or not RUN.fullmatch(path.name):
            continue
        try:
            require(path.name != protected, 'Referenced assembly')
            owned(path)
            items = inventory(path,cutoff)
            if (path/'cache/workbook/assembly.glb').exists():
                from kicad_agents.render_cache import cached_assembly
                from kicad_agents.work_queue import FileHashes
                files = FileHashes()
                coverage = files.get(board/'oomp_normalized/presentation/coverage.json')
                assembly = cached_assembly(scratch, state, coverage, files)
                if assembly and path in assembly.parents and not preview:
                    keep_assembly(scratch,path)
            if not preview:
                save_notes(path,items)
            removed[path.name] = erase(items, preview)
        except (OSError, ValueError, KeyError) as error:
            held[path.name] = str(error)
    return dict(removed=removed, held=held, main=current.name)

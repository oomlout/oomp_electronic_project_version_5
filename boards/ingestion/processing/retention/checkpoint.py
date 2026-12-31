"""Keep the published analysis and source fingerprints, without a build workspace."""
import hashlib
import os
from pathlib import Path

from kicad_agents.work_queue import FileHashes, load_json, save_json
from .working import (GEN, PROJECT, OWNER, RUN, STORE, direct, erase, inventory,
                      keep_assembly, owned, require, save_notes, scratch_for)

STATE = 'checkpoint.json'
EXTENSIONS = ('kicad_pcb','kicad_sch','kicad_pro','kicad_dru')


def loose(data, files):
    return {p.relative_to(data).as_posix():files.get(p) for p in data.rglob('*.kicad_sch')
            if not {'generated_data','production_auto_generate','oomp_design'}.intersection(
                p.relative_to(data).parts)}


def checkpoint(board, run, files):
    """Check the archived inputs against the jobs that consumed them, before pruning."""
    norm = board/'oomp_normalized'
    report = norm/'oomp/matches.json'
    ledger = load_json(board/'data_not_in_git/published_sha256.json')
    match = load_json(report)
    require(files.get(report) == ledger['oomp']['matches.json'] and
            files.get(run/PROJECT) == match['analysis_sha256'], 'Unverified match')
    manifest = load_json(run/GEN/'generated_manifest.json', {})
    require(manifest.get('generated_by') == OWNER and manifest.get('format') == 'component-yaml-v1'
            and manifest.get('analysis_sha256',match['analysis_sha256']) == match['analysis_sha256'],
            'Pending component migration')
    component_files = manifest['component_files']
    folder = run/GEN/'components'
    require(set(os.listdir(folder) if folder.exists() else []) == set(component_files) and
            all(files.get(folder/f) == sha for f,sha in component_files.items()), 'Component edits')
    record = dict(origin=run.name,analysis=match['analysis_sha256'],sheets={},jobs={})
    jobs = load_json(run/'cache/workbook/jobs.json',{})
    if not jobs:
        require(set(os.listdir(run)) == {'workbook'}, 'Missing stage history')
        return record  # Imported evidence only. Never satisfies match_is_current.
    result = load_json(run/'build_result.json')
    require(not any(result[k] for k in ('failures','pending','blocked','skipped')), 'Incomplete build')
    data = run/'workbook/data'
    for stage in ('extract','match'):
        require(jobs[stage]['completed_at'], 'Stage not finished')
        inputs = jobs[stage]['inputs']
        for path,digest in inputs.items():
            if Path(path).is_relative_to(run):
                require(files.get(Path(path)) == digest, 'Changed input '+path)
        record['jobs'][stage] = inputs
    extracted = run/'cache/workbook/extracted.json'
    require(files.get(extracted) and files.get(extracted) == jobs['match']['inputs'][str(extracted)],
            'Invalid extraction')
    cad = {f'working.{ext}':files.get(data/f'kicad_file.{ext}') for ext in EXTENSIONS}
    cad['error.txt'] = files.get(data/'error.txt')
    require(cad['working.kicad_pcb'] == match['pcb_sha256'], 'Changed PCB')
    record['cad'] = cad
    sheets = data/'kicad_file_sheets'
    record['sheets'] = {p.relative_to(sheets).as_posix():files.get(p)
                        for p in sheets.rglob('*.kicad_sch')}
    if not cad['working.kicad_sch']:
        record['loose'] = loose(data,files)
    return record


def current(board, work, files, state, stages):
    """Re-evaluate live inputs using the same stage definitions as an uncached match."""
    from action_run_normalized_eagle import workbook_settings
    from boards.matching.component_records.rollout.compatibility import export_only, migrated
    if not state.get('jobs') or state['analysis'] != files.get(work/'data/generated_data/project.json'):
        return False
    if (work/'working.yaml').read_text(encoding='utf8') != workbook_settings(board):
        return False
    converted = board/'oomp_normalized/original_converted'
    if any(files.get(converted/f) != sha for f,sha in {**state['cad'],**state['sheets']}.items()):
        return False
    if 'loose' in state and loose(converted,files) != state['loose']:
        return False
    original = work.parent.parent/state['origin']
    data = work/'data'
    internal = {data/f'kicad_file.{ext}':files.get(converted/f'working.{ext}') for ext in EXTENSIONS}
    internal[data/'error.txt'] = files.get(converted/'error.txt')
    internal[work.parent/'cache/workbook/extracted.json'] = state['jobs']['match'][
        str(original/'cache/workbook/extracted.json')]
    migrated_inputs = False
    for stage in ('extract','match'):
        previous = state['jobs'][stage]
        actual = stages.inputs(stage,work,files)
        if stage == 'extract':
            for key,sha in state['sheets'].items():
                actual[str(data/'kicad_file_sheets'/key)] = sha
        for key in list(actual):
            path = Path(key)
            if path.is_relative_to(work.parent):
                value = actual.pop(key)
                actual[str(original/path.relative_to(work.parent))] = internal.get(path,value)
        from boards.ingestion.processing.repairs.parser_upgrade import comparable
        previous = comparable(stage,previous,actual,converted)
        if previous != actual:
            if not export_only(stage,previous,actual):
                return False
            if not migrated_inputs and not migrated(board,work,files,origin=state['origin']):
                return False
            migrated_inputs = True
    return True


def fingerprint(root, paths, files):
    """Detect edits or additions before replacing the last persistent evidence."""
    h = hashlib.sha256()
    for p in sorted(Path(p) for p in paths if Path(p) != root/STATE):
        h.update(p.relative_to(root).as_posix().encode()+b'\0'+files.get(p).encode())
    return h.hexdigest()


def compact(board, run, preview=False):
    """Only after publication. A retry can finish pruning an interrupted checkpoint."""
    scratch = scratch_for(board)
    require(run.parent == scratch and RUN.fullmatch(run.name) and run.name!='run-generate',
            'Not a processing workspace')
    direct(run)
    items = inventory(run)
    files = FileHashes()
    state = load_json(run/STATE)
    if state is None:
        owned(run)
        state = checkpoint(board,run,files)
    else:
        require(state['origin']==run.name and files.get(run/PROJECT)==state['analysis']==
                load_json(board/'oomp_normalized/oomp/matches.json')['analysis_sha256'], 'Interrupted checkpoint changed')
    target = scratch/STORE
    previous = None
    if target.exists():
        previous = inventory(target)
        prior = load_json(target/STATE)
        require(prior['fingerprint']==fingerprint(target,previous[1],files),'Local analysis changes')
    dirs,paths,size = items
    retained = [Path(p) for p in paths if Path(p).is_relative_to(run/GEN)
                or Path(p) in (run/'workbook/working.yaml',run/'workbook/data/blender/model_bindings.json',
                               run/'workbook/data/blender/coverage.json')]
    signature = fingerprint(run,retained,files)
    require(state.get('fingerprint',signature)==signature, 'Checkpoint evidence changed')
    state['fingerprint'] = signature
    drop = set(paths)-set(map(str,retained))-{str(run/STATE)}
    removed = sum(os.stat(p).st_size for p in drop)
    if preview:
        return removed
    if (run/'cache/workbook/assembly.glb').is_file():
        keep_assembly(scratch,run)
    save_json(run/STATE,state)
    for p in drop:
        os.unlink(p)
    for d in reversed(dirs[1:]):
        if not os.listdir(d):
            os.rmdir(d)
    if previous:
        save_notes(target,previous)
        erase(previous)
    run.rename(target)
    return removed

"""Generate linked KiCad files and 2D viewers without invoking a 3D renderer."""
from pathlib import Path
import hashlib
import shutil
from tempfile import TemporaryDirectory

import yaml

from action_run_normalized_eagle import matched_analysis, prepare_workbook
from boards.definitions.sources.working import checked, checksum, copy_file
from kicad_agents.work_queue import queue_lock, load_json, save_json
from kicad_agents.kicad_project_action import convert_project
from kicad_agents.oomp_assembly import prepare_board, model_inputs
from project_config import ROOT, ensure_components


def inputs(norm, work, models):
    paths = [Path(__file__), Path(__file__).with_name('fields.py'), ROOT/'boards/build/sheets/working.py',
             norm/'oomp/matches.json']
    paths.extend(ROOT/'kicad_agents'/(name+'.py') for name in (
        'kicad_project_action','kicad_library_agent','kicad_validation_agent',
        'oomp_assembly','project_readme_action','interactive_html_bom_action','project_html_agent',
        'project_summary_agent','schematic_svg'))
    paths.extend(sorted(p for p in (norm/'original_converted').rglob('*') if p.is_file()))
    paths.extend(model_inputs(work,models))
    signature = hashlib.sha256()
    for path in paths:
        signature.update(path.name.encode()+b'\0')
        signature.update((checksum(path) if path.is_file() else 'absent').encode())
    return signature.hexdigest()


def publish(norm, folder, state, signature):
    previous = load_json(state,{}).get('files',{})
    files = {p.relative_to(folder).as_posix():checksum(p) for p in folder.rglob('*') if p.is_file()}
    old = {}
    obsolete = {}
    for name in previous.keys() | files.keys():
        if not name.startswith(('presentation/', 'oomp/')) or name=='oomp/matches.json':
            raise ValueError('Unexpected linked output '+name)
        target = checked(norm,name)
        if target.resolve()!=target.absolute():
            raise ValueError('Indirect linked output '+name)
        if target.exists():
            old[name] = checksum(target)
            if old[name] not in (previous.get(name), files.get(name)):
                raise ValueError(f'Local change or unmanaged file: {target}')
            if name not in files:
                if old[name]!=previous.get(name):
                    raise ValueError('Untracked obsolete output '+name)
                obsolete[name]=old[name]
    if obsolete:
        # A confirmed probe pad no longer has a populated component drawing.
        # Archive only owned outputs with the exact prior digest and a local receipt.
        if state.parent!=norm.parent/'data_not_in_git' or state.parent.resolve()!=state.parent.absolute():
            raise ValueError('Unexpected build state')
        history=state.parent/'linked_history'
        if history.resolve()!=history.absolute():raise ValueError('Indirect history')
        history.mkdir(exist_ok=True)
        for name,digest in obsolete.items():
            archived=checked(history,digest)
            if archived.exists() and checksum(archived)!=digest:raise ValueError('Archive conflict')
            if not archived.exists():copy_file(checked(norm,name),archived)
        save_json(checked(history,checksum(state)+'.json'),{'files':obsolete})
    for name,digest in files.items():
        if old.get(name)!=digest:
            copy_file(folder/name,checked(norm,name))
    for name,digest in obsolete.items():
        target=checked(norm,name)
        if checksum(target)!=digest or checksum(checked(history,digest))!=digest:
            raise ValueError('Changed while archiving '+name)
        target.unlink()
    save_json(state,{'signature':signature,'files':files})


def generate(board, *, force=False):
    norm = board/'oomp_normalized'
    state = board/'data_not_in_git/linked.json'
    with queue_lock(state.parent,wait=True), TemporaryDirectory(prefix='oomplink-') as temp:
        stage = Path(temp)
        converted = norm/'original_converted'
        matches = load_json(norm/'oomp/matches.json')
        analysis = matched_analysis(board,converted,matches)
        project = load_json(analysis)
        if matches['references'] != {c['reference']:c['oomp'] for c in project['components']}:
            raise ValueError('Published matches differ from the saved analysis')
        work = prepare_workbook(board,stage,converted).rename(stage/'oomp_project_input')
        data = work/'data'
        generated = data/'generated_data'
        generated.mkdir(exist_ok=True)
        shutil.copyfile(analysis,generated/'project.json')
        models = ensure_components()
        signature = inputs(norm,work,models)
        old = load_json(state,{})
        if (not force and old.get('signature')==signature and old.get('files')
                and all((norm/name).is_file() and checksum(checked(norm,name))==digest
                        for name,digest in old['files'].items())):
            return 'current'
        details = yaml.safe_load((work/'working.yaml').read_bytes())
        details.update(directory=str(work),parts_directory=str(models),regenerate_pngs=True)
        print('    Validating OOMP KiCad design against saved match evidence',flush=True)
        from kicad_agents.project_git_action import project_roots, referenced_sheets
        import json
        primary=converted/'working.kicad_sch'
        corrected,roots=project_roots(primary)
        if corrected is not None:
            (data/'kicad_file.kicad_pro').write_bytes((json.dumps(corrected,indent=2,ensure_ascii=False)+'\n').encode('utf8'))
        result = convert_project(details,verified_analysis=project)
        if not result or result['validation']['status']!='passed':
            raise ValueError('KiCad validation failed')
        output = stage/'out'
        linked = output/'oomp'
        shutil.copytree(data/'oomp_design',linked)
        for path in converted.iterdir():
            if path.suffix=='.pretty':
                shutil.copytree(path,linked/path.name)
            elif path.suffix in ('.kicad_sym','.kicad_dru'):
                shutil.copy2(path,linked/path.name)
        for name in ('working.kicad_pcb','working.kicad_pro','working.kicad_sch','sym-lib-table','fp-lib-table'):
            if not (linked/name).is_file():
                raise ValueError('Missing linked project file '+name)
        if len(roots)>1 or corrected is not None:
            def sheet_paths(directory):
                return {p.relative_to(directory.resolve()) for p in referenced_sheets(directory/'working.kicad_sch')}
            expected=sheet_paths(converted)
            if sheet_paths(linked)!=expected or {p.relative_to(linked) for p in linked.rglob('*.kicad_sch')}!={Path('working.kicad_sch'),*expected}:
                raise ValueError('Linked schematic set differs from converted source')
        coverage = prepare_board(work,models,stage/'placement-check.kicad_pcb')
        coverage['project'] = board.name
        print('    Model registration',coverage['counts'],flush=True)
        save_json(linked/'model_references.json',coverage)
        from kicad_agents.project_readme_action import document_project_part
        from kicad_agents.interactive_html_bom_action import generate_interactive_html_bom
        document_project_part(details,project)
        generate_interactive_html_bom(details)
        presentation = output/'presentation'
        shutil.copytree(generated/'src',presentation/'data/generated_data/src')
        for path in [work/'board_explorer.html',data/'interactivehtmlbom/ibom.html']:
            if not path.is_file() or path.stat().st_size<512:
                raise ValueError('Missing or empty viewer '+path.name)
            shutil.copy2(path,presentation/path.name)
        publish(norm,output,state,signature)
        return 'prepared'


if __name__=='__main__':
    import sys
    print(generate(ROOT/'parts'/sys.argv[1]))


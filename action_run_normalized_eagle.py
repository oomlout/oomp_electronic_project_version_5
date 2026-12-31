"""Build a normalized board or refresh one set of published outputs."""
import argparse
from collections import Counter, defaultdict
from contextlib import redirect_stdout, redirect_stderr
from datetime import datetime
import hashlib
import math
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time
import traceback
from pathlib import Path

import yaml

from boards.build.render_queue import working as render_queue
from project_config import ROOT, COMPONENT_PARTS, COMPONENT_INDEX, ensure_components
from kicad_agents.kicad_cli import find_kicad_cli, supports_project_import
from kicad_agents.normalized_readme import board_readme
from kicad_agents.oomp_assembly import blender_executable
from kicad_agents.project_git_action import referenced_sheets, project_roots
from kicad_agents.review_log import group_key, print_match_report, read_evidence, review_result
from kicad_agents.work_queue import FileHashes, activity, load_json, progress, queue_lock, run_queue, save_json
from kicad_agents.workbook_stages import WorkbookStages


MATCH_OUTPUTS = ('oomp/matches.json', 'presentation/part_counts.json', 'presentation/unmatched_parts.json')
MATCH_PENDING = 'match_refresh.pending'


def checksum(file):
    with file.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def inventory(directory):
    return {p.relative_to(directory).as_posix(): checksum(p)
            for p in directory.rglob('*') if p.is_file()}


def conversion_inputs(board):
    from boards.definitions.sources.working import materialize
    original = materialize(board)
    manifest = yaml.safe_load((original/'source_manifest.yaml').read_bytes())
    records = {row['path']: row['sha256'] for row in manifest['files']}
    for name in records:
        relative = Path(name)
        if relative.anchor or '..' in relative.parts or not (original/name).resolve().is_relative_to(original.resolve()):
            raise ValueError(f'Invalid source manifest path: {name}')
        digest = checksum(original/name)
        if digest != records[name]:
            progress(f'{name} changed since migration | SHA-256 {digest}', indent=8)
        records[name] = digest
    if manifest['format'] == 'kicad' and 'working.kicad_pcb' in records:
        item={'format': 'kicad', 'files': records}
        pcb_data=(original/'working.kicad_pcb').read_bytes()
        if b'(module ' in pcb_data:
            from boards.definitions.working import read
            cfg=ROOT/'config/part_details'/board.name/'working.yaml'
            if cfg.is_file() and read(cfg).get('catalogue_expansion',{}).get('linked_cad'):
                from boards.ingestion.legacy_board import working as legacy
                item['legacy_upgrade']=checksum(Path(legacy.__file__))
                from boards.ingestion.processing.repairs import perimeter
                if perimeter.applies(pcb_data):
                    item['footprint_outline']=checksum(Path(perimeter.__file__))
        elif b'oval' in pcb_data:
            from boards.ingestion.expansion import oval
            if oval.SHORT.search(pcb_data):
                from boards.definitions.working import read
                cfg=ROOT/'config/part_details'/board.name/'working.yaml'
                if cfg.is_file() and read(cfg).get('catalogue_expansion',{}).get('linked_cad'):
                    item['equal_axis_drill']=checksum(Path(oval.__file__))
        if manifest.get('local_libraries'):
            from boards.ingestion.local_libraries import working as libs
            item['local_libraries']=dict(recipe=checksum(Path(libs.__file__)),tables=manifest['local_libraries'])
        if manifest.get('legacy_sheet') in ('Eeschema 2','Eeschema 4','Eeschema 5'):
            from boards.ingestion.legacy_schematic import working as legacy_sch
            required={'working.sch','working.pro'}
            if manifest.get('symbol_recovery'):
                from boards.ingestion.legacy_recovery.production.library import inputs as recovery_inputs
                item['symbol_recovery']=recovery_inputs(ROOT/'config/part_details'/board.name,manifest)
                from boards.ingestion.legacy_recovery.production import board as recovered_board
                if records['working.kicad_pcb'] in (recovered_board.COORDINATE,recovered_board.REFERENCE):
                    item['verified_rewrite']=checksum(Path(recovered_board.__file__))
            else:required.add('working-cache.lib')
            if not required<=records.keys():raise ValueError('Missing legacy sources')
            item['legacy_sheet']=checksum(Path(legacy_sch.__file__))
            from boards.ingestion.processing.repairs import paper
            sheet_data=(original/'working.sch').read_bytes()
            if paper.layout(sheet_data):
                item['legacy_paper']=checksum(Path(paper.__file__))
            if 'symbol_recovery' not in item:
                from boards.ingestion.processing.repairs import special, syntax
                recipe=special.recipe(board.name,records)
                if recipe:
                    item['special_legacy']={'kind':recipe,'recipe':checksum(Path(special.TRANSLATORS[recipe].__file__))}
                    if recipe=='ground':
                        item['special_legacy']['export']=checksum(Path(special.single.__file__))
                if syntax.applies(sheet_data) and syntax.normalize(sheet_data,(original/'working-cache.lib').read_bytes())[1]:
                    item['legacy_syntax']=checksum(Path(syntax.__file__))
            from boards.ingestion.expansion import legacy_identity
            kind=legacy_identity.applies(board.name,records)
            if kind:item['legacy_identity']={'kind':kind,'recipe':checksum(Path(legacy_identity.__file__))}
            elif 'legacy_upgrade' in item and 'symbol_recovery' not in item:
                from boards.ingestion.processing.repairs import references
                if references.applies(board.name,records):
                    item['legacy_references']=checksum(Path(references.__file__))
        return item
    if manifest['format'] == 'eagle' and {'working.brd', 'working.sch'} <= records.keys():
        from boards.ingestion.expansion import eagle_labels
        from boards.ingestion.expansion import eagle_nets
        item = {'format': 'eagle', 'files': records}
        from boards.ingestion.expansion import eagle_supply
        if eagle_supply.applies(board.name,records):
            item['supply_net']=checksum(Path(eagle_supply.__file__))
        if eagle_nets.applies(board.name, records):
            item['net_layer'] = checksum(Path(eagle_nets.__file__))
        if eagle_labels.applies(board.name, records):
            item['clock_label'] = checksum(Path(eagle_labels.__file__))
        return item
    if manifest['format'] == 'eagle' and manifest.get('eagle_via_array') and 'working.brd' in records:
        from boards.ingestion.eagle.working import via_array
        array = via_array((original/'working.brd').read_bytes())
        if array != manifest['eagle_via_array'] or (original/'working.sch').exists():
            raise ValueError('Reviewed Eagle board-only source has changed')
        return {'format': 'eagle', 'files': records, 'eagle_via_array': array}
    raise ValueError('Conversion requires a KiCad PCB or a paired Eagle board and schematic')


def legacy_import(board):
    """Read input hashes from the last logged publication, even if a later push failed."""
    for path in sorted((board/'log').glob('run-*.log'), reverse=True):
        text = path.read_text(encoding='utf-8', errors='replace')
        if not re.search(r'(?m)\] Published [^\r\n]*[/\\]original_converted\s*$', text):
            continue
        files = dict(re.findall(r'(?m)\] Verified (.*?) \| SHA-256 ([0-9a-f]{64})\s*$', text))
        retry = ('] Action: convert' in text and '] GitHub checkpoint:' not in text
                 and re.search(r'with exit code [1-9]\d*', text) is not None)
        return files, retry
    return {}, False


def conversion_is_current(board, inputs):
    destination = board/'oomp_normalized/original_converted'
    if not destination.is_dir():
        return False
    ledger = board/'data_not_in_git/published_sha256.json'
    saved = load_json(ledger, {})
    previous = saved.get('original_converted')
    native = inputs['format'] == 'kicad'
    required = inputs['files'] if native else ('working.kicad_pcb', 'working.kicad_sch', 'working.kicad_pro')
    if inputs.get('eagle_via_array'):
        required = ('working.kicad_pcb',)
        if (destination/'working.kicad_sch').exists():
            return False
    if inputs.get('legacy_sheet'):
        required=set(required)|{'working.kicad_sch','working.kicad_pro','legacy_sheet.json'}
    if any(not (destination/name).is_file() for name in set(previous or ()) | set(required)):
        return False
    if not all((destination/name).stat().st_size for name in required if name.startswith('working.kicad_')):
        return False
    retry = False
    if 'conversion_inputs' in saved:
        current = saved['conversion_inputs'] == inputs
    elif native:
        if previous is None:
            previous = inventory(destination)  # First-time adoption of an unrecorded native copy.
        current = not inputs.get('local_libraries') and not inputs.get('legacy_upgrade') and not inputs.get('legacy_sheet') and previous == inputs['files']
    else:
        files, retry = legacy_import(board)
        current = not inputs.get('supply_net') and not inputs.get('clock_label') and files == inputs['files']
    if current and saved.get('conversion_inputs') != inputs:
        saved.update(conversion_inputs=inputs, conversion_needs_checkpoint=retry)
        if previous is not None:
            saved['original_converted'] = previous
        save_json(ledger, saved)
    return current


def convert_sources(board, run, inputs):
    original = board/'oomp_normalized/original'
    converted = run/'publish/original_converted'
    converted.mkdir(parents=True)
    for name, digest in inputs['files'].items():
        progress(f'Verified {name} | SHA-256 {digest}', indent=8)
    if inputs['format'] == 'kicad':
        for name in inputs['files']:
            (converted/name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(original/name, converted/name)
        if inputs.get('equal_axis_drill'):
            from boards.ingestion.expansion.oval import expanded
            layout=converted/'working.kicad_pcb'
            layout.write_bytes(expanded(layout.read_bytes()))
            progress('Expanded verified equal-axis oval drill dimensions in converted copy',indent=8)
        if inputs.get('local_libraries'):
            from boards.ingestion.local_libraries.working import relocate
            relocate(converted,yaml.safe_load((original/'source_manifest.yaml').read_bytes()))
        if inputs.get('verified_rewrite'):
            subprocess.run([sys.executable,'-B','-m','boards.ingestion.legacy_recovery.production.board',
                            str(converted/'working.kicad_pcb')],cwd=ROOT,timeout=60,check=True,
                           creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
        elif inputs.get('footprint_outline'):
            from boards.ingestion.processing.repairs.perimeter import upgrade
            upgrade(converted/'working.kicad_pcb')
        elif inputs.get('legacy_upgrade'):
            from boards.ingestion.legacy_board.working import upgrade
            upgrade(converted/'working.kicad_pcb')
        if inputs.get('legacy_sheet'):
            from boards.ingestion.legacy_schematic.working import upgrade as convert_sheet
            if inputs.get('special_legacy'):
                from functools import partial
                from boards.ingestion.processing.repairs import special
                kind=inputs['special_legacy']['kind']
                if kind=='single':
                    if not inputs.get('footprint_outline'):
                        raise ValueError('Missing verified footprint outline')
                    convert_sheet=special.single.upgrade
                elif kind=='ground':
                    convert_sheet=special.ground.upgrade
                elif kind in ('policies','symbols'):
                    convert_sheet=partial(special.TRANSLATORS[kind].upgrade,convert_sheet)
                else:
                    raise ValueError('Unknown legacy recipe')
            if inputs.get('legacy_paper'):
                from functools import partial
                from boards.ingestion.processing.repairs import paper
                convert_sheet=partial(paper.upgrade,convert_sheet)
            if inputs.get('legacy_references'):
                from functools import partial
                from boards.ingestion.processing.repairs import references
                convert_sheet=partial(references.upgrade,convert_sheet)
            if inputs.get('legacy_syntax'):
                from functools import partial
                from boards.ingestion.processing.repairs import syntax
                convert_sheet=partial(syntax.upgrade,convert_sheet)
            if inputs.get('symbol_recovery'):
                evidence=convert_sheet(converted,find_kicad_cli(),original/'working.kicad_pcb',
                                       recovery=ROOT/'config/part_details'/board.name)
            elif inputs.get('legacy_identity'):
                from boards.ingestion.expansion.legacy_identity import convert
                evidence=convert(converted,original,inputs['legacy_identity']['kind'],convert_sheet,find_kicad_cli())
            else:evidence=convert_sheet(converted,find_kicad_cli(),original/'working.kicad_pcb')
            progress('Verified legacy sheet '+str(evidence),indent=8)
        progress('Copied verified native KiCad sources', indent=8)
        return converted
    cli = find_kicad_cli()
    if inputs.get('eagle_via_array'):
        from boards.ingestion.eagle.working import import_array
        with activity('Importing reviewed Eagle via array without a schematic', indent=4):
            import_array(cli, original, converted, inputs['eagle_via_array'])
        return converted
    if not supports_project_import(cli):
        raise RuntimeError('Eagle conversion requires KiCad CLI project import')
    # CreateProcess can reject a long working directory even when Python can
    # access the same files. Keep both the import and its generated library paths short.
    if inputs.get('net_layer') or (sys.platform == 'win32' and len(str(converted.resolve()/'working.kicad_pcb')) >= 248):
        with tempfile.TemporaryDirectory(prefix='oomp-') as temp:
            short = Path(temp)
            for ext in ('brd', 'sch'):
                shutil.copy2(original/f'working.{ext}', short/f'working.{ext}')
            output = short/'out'
            output.mkdir()
            if inputs.get('net_layer'):
                from boards.ingestion.expansion import eagle_nets
                if not eagle_nets.applies(board.name,inputs['files']):
                    raise ValueError('Net layer restoration requires reviewed sources')
                expected=eagle_nets.restore(short)
            import_eagle(cli, short, output)
            if inputs.get('net_layer'):
                eagle_nets.verify(cli,output,expected)
                progress('Restored missing Eagle Nets layer in temporary import and verified 19 wires across six nets',indent=8)
            shutil.copytree(output, converted, dirs_exist_ok=True)
    else:
        import_eagle(cli, original, converted)
    if inputs.get('supply_net'):
        from boards.ingestion.expansion import eagle_supply
        progress(eagle_supply.restore(cli,converted,original,board.name,inputs['files']),indent=8)
    if inputs.get('clock_label'):
        from boards.ingestion.expansion import eagle_labels
        progress(eagle_labels.restore(cli, converted, board.name, inputs['files']), indent=8)
    return converted


def import_eagle(cli, original, converted):
    command = [str(cli), 'import', '--output', str(converted/'working'),
               str(original/'working.brd'), str(original/'working.sch')]
    with activity('Importing the Eagle PCB and schematic together', indent=4):
        progress(subprocess.list2cmdline(command), indent=8)
        with subprocess.Popen(command, cwd=converted, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace',
                              creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0)) as child:
            try:
                for line in child.stdout:
                    progress(line.rstrip('\r\n'), indent=8)
                if child.wait():
                    raise subprocess.CalledProcessError(child.returncode, command)
            except BaseException:
                if child.poll() is None:
                    child.kill()
                raise
    for ext in ('kicad_pro', 'kicad_pcb', 'kicad_sch'):
        if not (converted/f'working.{ext}').stat().st_size:
            raise ValueError(f'Empty imported {ext}')


def prepare_workbook(board, run, converted):
    if not (converted/'working.kicad_pcb').is_file():
        raise ValueError('Converted PCB missing. Run action_convert_only.bat for this board first.')
    work = run/'workbook'
    data = work/'data'
    shutil.copytree(converted, data)
    for ext in ('kicad_pro', 'kicad_pcb', 'kicad_sch', 'kicad_dru'):
        source = data/f'working.{ext}'
        if source.is_file():
            source.rename(data/f'kicad_file.{ext}')
    schematic = converted/'working.kicad_sch'
    for sheet in referenced_sheets(schematic) if schematic.exists() else ():
        target = data/'kicad_file_sheets'/sheet.relative_to(converted.resolve())
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(sheet, target)
    for suffix in ('.brd', '.sch'):
        source = board/'oomp_normalized/original'/('working'+suffix)
        if source.is_file():
            shutil.copy2(source, data/('source_eagle'+suffix))
    (work/'working.yaml').write_text(workbook_settings(board), encoding='utf-8')
    return work


def workbook_settings(board):
    settings = yaml.safe_load((board/'working.yaml').read_bytes())
    settings['project_file_basename'] = 'working'
    return yaml.safe_dump(settings)


def collect_matches(publish, work):
    generated = work/'data/generated_data'
    project = load_json(generated/'project.json')
    save_json(publish/'oomp/matches.json', {
        'catalogue_sha256': checksum(COMPONENT_INDEX),
        'analysis_sha256': checksum(generated/'project.json'),
        'pcb_sha256': checksum(work/'data/kicad_file.kicad_pcb'),
        'references': {c['reference']: c['oomp'] for c in project['components']}})
    presentation = publish/'presentation'
    presentation.mkdir(exist_ok=True)
    shutil.copy2(generated/'unmatched_parts.json', presentation/'unmatched_parts.json')
    save_json(presentation/'part_counts.json', project['summary'])


def collect_outputs(board, run, work):
    publish = run/'publish'
    data = work/'data'
    generated = data/'generated_data'
    oomp = publish/'oomp'
    shutil.copytree(data/'oomp_design', oomp)
    # The converted library tables can still reference the imported local libraries.
    for item in (publish/'original_converted').iterdir():
        if item.suffix == '.pretty':
            shutil.copytree(item, oomp/item.name)
        elif item.suffix == '.kicad_sym':
            shutil.copy2(item, oomp/item.name)
    shutil.copytree(data/'production_auto_generate', oomp/'production')
    presentation = publish/'presentation'
    presentation.mkdir()
    shutil.copy2(work/'board_explorer.html', presentation/'board_explorer.html')
    shutil.copy2(data/'interactivehtmlbom/ibom.html', presentation/'ibom.html')
    shutil.copytree(work/'images', presentation/'images')
    shutil.copytree(generated/'src', presentation/'data/generated_data/src')
    collect_matches(publish, work)
    shutil.copy2(data/'blender/coverage.json', presentation/'coverage.json')
    (publish/'README.md').write_text(board_readme(board/'oomp_normalized/original', publish,
                                      load_json(data/'blender/coverage.json')), encoding='utf-8')


def matches_committed_output(path, digest):
    if not path.is_relative_to(ROOT):
        return False
    relative = path.relative_to(ROOT).as_posix()
    try:
        result = subprocess.run(['git', 'cat-file', 'blob', f'HEAD:{relative}'], cwd=ROOT,
                                stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    except FileNotFoundError:
        return False
    return result.returncode == 0 and hashlib.sha256(result.stdout).hexdigest() == digest


def publish_outputs(board, run, published=('original_converted', 'oomp', 'presentation', 'README.md'),
                    *, inputs=None, checkpoint_pending=False, render_action=None):
    normalized = board/'oomp_normalized'
    destinations = {name: (board if name == 'README.md' else normalized)/name for name in published}
    def digest(path):
        return inventory(path) if path.is_dir() else checksum(path)

    hashes = board/'data_not_in_git/published_sha256.json'
    previous = load_json(hashes, {})
    current = dict(previous)
    for name in published:
        path = destinations[name]
        group, _, filename = name.partition('/')
        old = previous.get(group)
        if filename:
            old = (old or {}).get(filename)
        empty_render = name == 'presentation/images/pcb_studio.png' and path.is_file() and not path.stat().st_size
        if path.exists() and not empty_render:
            actual = digest(path)
            # A fresh checkout can have committed reports but no local publication ledger.
            if old is None and isinstance(actual, str):
                if matches_committed_output(path, actual):
                    old = actual
            if actual != old and not (name == 'original_converted' and isinstance(old, dict)
                                      and isinstance(actual, dict) and actual.items() <= old.items()):
                raise RuntimeError(f'Existing output has local changes: {path}. New output is in {run / "publish"}')
        new = digest(run/'publish'/name)
        if filename:
            current[group] = {**current.get(group, {}), filename: new}
        else:
            current[name] = new
    if published == MATCH_OUTPUTS:
        current['match_needs_checkpoint'] = checkpoint_pending
    if render_action in ('match','setup','full'):
        current['analysis_run'] = run.name
    if render_action == 'match':
        render_queue.plan(board, current, load_json(run/'publish/oomp/matches.json'),
                          run/'workbook/data/generated_data/project.json')
    elif render_action == 'setup':
        current[render_queue.PENDING] = 'prepared scene'
    elif render_action == 'full':
        current.pop(render_queue.PENDING, None)
    if inputs is not None:
        current.update(conversion_inputs=inputs, conversion_needs_checkpoint=checkpoint_pending)
    backup = run/'previous'
    backup.mkdir(exist_ok=True)
    moved, installed = [], []
    try:
        for name in published:
            path = destinations[name]
            path.parent.mkdir(parents=True, exist_ok=True)
            if path.exists():
                (backup/name).parent.mkdir(parents=True, exist_ok=True)
                path.rename(backup/name)
                moved.append(name)
            (run/'publish'/name).rename(path)
            installed.append(name)
            progress(f'Published {path}', indent=8)
        save_json(hashes, current)
    except BaseException:
        for name in reversed(installed):
            destinations[name].rename(run/'publish'/name)
        for name in moved:
            (backup/name).rename(destinations[name])
        raise


def matched_analysis(board, converted, matches, *, with_coverage=False, files=None):
    """Find the exact local analysis behind the published reference report."""
    hash_file = files.get if files else checksum
    digest = hash_file(converted/'working.kicad_pcb')
    if matches.get('pcb_sha256', digest) != digest:
        raise ValueError('The converted board changed. Run action_match_only.bat first.')
    scratch = board/'data_not_in_git'
    primary=converted/'working.kicad_sch'
    extra=project_roots(primary)[1][1:] if primary.is_file() else []
    from boards.ingestion.processing.retention.working import candidates
    for project in candidates(scratch,load_json(scratch/'published_sha256.json',{})):
        if extra:
            child=project.parents[1]/'kicad_file_sheets'
            saved = load_json(project.parents[3]/'checkpoint.json', {}).get('sheets', {})
            def saved_hash(p):
                key = p.relative_to(converted.resolve())
                if key.as_posix() in saved:
                    return saved[key.as_posix()]
                return hash_file(child/key) if (child/key).is_file() else None
            if any(saved_hash(p) != hash_file(p) for p in extra):
                continue
        if with_coverage and not (project.parents[1]/'blender/coverage.json').is_file():
            continue
        if matches.get('analysis_sha256'):
            if hash_file(project) == matches['analysis_sha256']:
                return project
        else:
            # Workbooks published before individual actions have no analysis digest.
            pcb = project.parents[1]/'kicad_file.kicad_pcb'
            if pcb.is_file() and checksum(pcb) == digest:
                rows = load_json(project)['components']
                if {c['reference']: c['oomp'] for c in rows} == matches['references']:
                    return project
    raise ValueError('Saved match analysis missing. Run action_match_only.bat for this board first.')


def match_is_current(board, files):
    if (board/'data_not_in_git'/MATCH_PENDING).exists():
        return False
    normalized = board/'oomp_normalized'
    published = load_json(board/'data_not_in_git/published_sha256.json', {})
    for name in MATCH_OUTPUTS:
        group, filename = name.split('/')
        digest = files.get(normalized/name)
        if digest is None or digest != published.get(group, {}).get(filename, digest):
            return False
    converted = normalized/'original_converted'
    matches = load_json(normalized/MATCH_OUTPUTS[0])
    try:
        analysis = matched_analysis(board, converted, matches)
    except ValueError:
        return False
    work = analysis.parents[2]
    cache = work.parent/'cache'
    jobs = load_json(cache/work.name/'jobs.json', {})
    stages = WorkbookStages(cache)
    state = load_json(work.parent/'checkpoint.json')
    if state is not None:
        from boards.ingestion.processing.retention.checkpoint import current
        return current(board, work, files, state, stages)
    # Existing successful runs already saved the exact matcher, catalogue and
    # workbook hashes. Check those before comparing today's sources to the workbook.
    migrated_inputs = False
    for stage in ('extract', 'match'):
        previous = jobs.get(stage, {}).get('inputs')
        actual = stages.inputs(stage, work, files)
        from boards.ingestion.processing.repairs.parser_upgrade import comparable
        previous = comparable(stage, previous, actual, converted)
        if previous != actual:
            from boards.matching.component_records.rollout.compatibility import export_only, migrated
            if not export_only(stage, previous, actual):
                return False
            if not migrated_inputs and not migrated(board, work, files):
                return False
            migrated_inputs = True
    if (work/'working.yaml').read_text(encoding='utf-8') != workbook_settings(board):
        return False
    data = work/'data'
    for ext in ('kicad_pcb', 'kicad_pro', 'kicad_sch', 'kicad_dru'):
        if files.get(converted/f'working.{ext}') != files.get(data/f'kicad_file.{ext}'):
            return False
    if (converted/'working.kicad_sch').is_file():
        # A change to the set of references also changes the referring sheet.
        sheets = data/'kicad_file_sheets'
        for sheet in sheets.rglob('*.kicad_sch'):
            if files.get(sheet) != files.get(converted/sheet.relative_to(sheets)):
                return False
    else:
        # With no root schematic the extractor discovers sheets by filename.
        def loose_sheets(directory):
            return {p.relative_to(directory): files.get(p) for p in directory.rglob('*.kicad_sch')
                    if not {'generated_data', 'production_auto_generate', 'oomp_design'}.intersection(
                        p.relative_to(directory).parts)}
        if loose_sheets(converted) != loose_sheets(data):
            return False
    return files.get(converted/'error.txt') == files.get(data/'error.txt')


def clear_matches(board):
    normalized = board/'oomp_normalized'
    ledger = board/'data_not_in_git/published_sha256.json'
    saved = load_json(ledger, {})
    removed = 0
    for name in MATCH_OUTPUTS:
        path = normalized/name
        if not path.parent.resolve().is_relative_to(board.resolve()):
            raise ValueError(f'Match output outside board: {path}')
        if path.is_file():
            path.unlink()
            progress(f'Cleared {name}', indent=8)
            removed += 1
        group, filename = name.split('/')
        saved.get(group, {}).pop(filename, None)
    saved.pop('match_needs_checkpoint', None)
    if ledger.exists():
        save_json(ledger, saved)
    if not removed:
        progress('No published matches to clear', indent=4)
        return 'current'


def render_board_faces(work):
    from kicad_agents.project_summary_agent import STYLE_TEMPLATE, _make_board_png, _make_board_svg

    generated = work/'data/generated_data'
    project = load_json(generated/'project.json')
    style = yaml.safe_load(STYLE_TEMPLATE.read_bytes())
    src = generated/'src'
    src.mkdir(exist_ok=True)
    for side, stem in [('front', 'board'), ('back', 'board_bottom')]:
        svg = src/(stem + '.svg')
        _make_board_svg(svg, work, project, project['components'], style, COMPONENT_PARTS,
                        board_side=side, mirror_view=side == 'back')
        result = _make_board_png(svg, svg.with_suffix('.png'),
                                 maximum_dimension=style['board_svg'].get('png_maximum_dimension', 1600))
        if not result['available']:
            raise RuntimeError(f'Failed to render the {side} board view')


def run_stages(work, run, models, mode):
    from dataclasses import replace

    cache = run/'cache'
    stages = WorkbookStages(cache, models, regenerate_pngs=True)
    if mode in ('full', 'setup'):
        graph = stages.make(['docs', 'images', 'ibom', 'production',
                             'blender' if mode == 'full' else 'assembly'])
    else:
        selected = ('extract', 'match') if mode == 'match' else ('images', 'assembly', 'blender')
        available = stages.make(selected)
        # Prerequisites outside the selection were loaded from published outputs.
        graph = {name: replace(available[name], dependencies=tuple(
            dep for dep in available[name].dependencies if dep in selected)) for name in selected}

    def record_stage(directory, event, record):
        if event['stage'] == 'match' and event['status'] == 'ran':
            evidence = read_evidence(directory, 'match')
            save_json(run/'match_report.json', evidence)
            print_match_report(evidence)

    result = run_queue([work], graph, cache, seed=42, on_result=record_stage)
    save_json(run/'build_result.json', result)
    if result['failures'] or result['pending']:
        raise RuntimeError(f'Build incomplete. See {run/"build_result.json"}')


def checkpoint_call(operation, *args, **kwargs):
    try:
        return operation(*args, **kwargs)
    except Exception as error:
        progress(f'Git checkpoint failed: {error}', indent=4)
        raise SystemExit(3) from error


def record_stage_checkpoint(board, checkpoints, pending_key='conversion_needs_checkpoint'):
    ledger = board/'data_not_in_git/published_sha256.json'
    def mark_recorded():
        saved = load_json(ledger)
        saved[pending_key] = False
        save_json(ledger, saved)
    checkpoint_call(checkpoints.record, board, on_saved=mark_recorded)


def conversion_status(board, checkpoints=None):
    """Check sources immediately before the board's turn; retry pending publication under the lock."""
    normalized = board/'oomp_normalized'
    original = normalized/'original'
    if not (original/'source_manifest.yaml').is_file() or not (
            (original/'working.kicad_pcb').is_file() or
            ((original/'working.brd').is_file() and ((original/'working.sch').is_file() or
             yaml.safe_load((original/'source_manifest.yaml').read_bytes()).get('eagle_via_array')))):
        return 'missing inputs'
    if (normalized/'original_converted').is_dir():
        scratch = board/'data_not_in_git'
        with queue_lock(scratch):
            if conversion_is_current(board, conversion_inputs(board)):
                if load_json(scratch/'published_sha256.json').get('conversion_needs_checkpoint'):
                    if checkpoints is None:
                        return 'checkpoint pending'
                    progress(f'{board.name} | source unchanged; retrying Git checkpoint only')
                    record_stage_checkpoint(board, checkpoints)
                return 'current'
    return 'needs conversion'


class BoardLog:
    """Mirror Python and streamed KiCad output to the terminal and the board log."""

    def __init__(self, terminal, log):
        self.terminal = terminal
        self.log = log
        self.line_start = True

    def write(self, text):
        for part in text.splitlines(keepends=True):
            if self.line_start:
                self.log.write(f'[{datetime.now().astimezone().isoformat(timespec="milliseconds")}] ')
            self.log.write(part)
            self.line_start = part.endswith('\n')
        return self.terminal.write(text)

    def flush(self):
        self.log.flush()
        self.terminal.flush()


def run_logged_action(board, mode, checkpoints, files=None, *, force=False):
    logs = board/'log'
    logs.mkdir(exist_ok=True)
    path = logs/f'run-{datetime.now():%Y%m%d-%H%M%S-%f}.log'
    with path.open('x', encoding='utf-8', buffering=1) as file:
        stream = BoardLog(sys.stdout, file)
        with redirect_stdout(stream), redirect_stderr(stream):
            progress(f'Board: {board.name}')
            progress(f'Action: {mode}', indent=4)
            progress(f'Log: {path}')
            start = time.monotonic()
            code = 1
            status = None
            try:
                status = run_action(board, mode, checkpoints, files, force=force)
                code = 0
            except KeyboardInterrupt:
                code = 130
                raise
            except SystemExit as error:
                code = error.code
                raise
            except Exception as error:
                status = str(error)
                traceback.print_exc()
            finally:
                progress(f'Finished in {time.monotonic() - start:.1f}s with exit code {code}')
    return code, status


def conversion_queue():
    from kicad_agents.board_checkpoints import BoardCheckpoints

    progress('Resuming Git publication checkpoints for the queue')
    checkpoints = checkpoint_call(BoardCheckpoints, ROOT)
    checkpoint_call(checkpoints.resume)
    boards = sorted((ROOT/'parts').glob('oomp_project_*'))
    completed = current = missing = 0
    failed = []
    for index, board in enumerate(boards, 1):
        label = f'[{index}/{len(boards)}] {board.name}'
        try:
            start = time.perf_counter()
            status = conversion_status(board, checkpoints)
            if status == 'current':
                message = f'{label} | skipped: source unchanged ({time.perf_counter()-start:.3f}s)'
                progress(message)
                now = datetime.now().astimezone()
                logs = board/'log'
                logs.mkdir(exist_ok=True)
                (logs/f'convert-check-{now:%Y%m%d-%H%M%S-%f}.log').write_text(
                    f'[{now.isoformat()}] {message}\n', encoding='utf-8')
                current += 1
                continue
            if status == 'missing inputs':
                progress(f'{label} | skipped: missing conversion inputs')
                missing += 1
                continue
            progress(f'{label} | conversion required')
            code, _ = run_logged_action(board, 'convert', checkpoints)
            if code:
                failed.append(board.name)
            else:
                completed += 1
        except (OSError, ValueError, RuntimeError, yaml.YAMLError) as error:
            progress(f'{label} | failed: {error}')
            failed.append(board.name)
    progress(f'Finished convert | {completed} completed, {current} already current, '
             f'{missing} missing inputs, {len(failed)} failed')
    for name in failed:
        progress(name, indent=4)
    return 1 if failed or not (completed or current) else 0


def match_queue(mode, checkpoints, *, board=None, filter_text='', minutes=None, seed=None, force=False):
    boards = [board] if board else sorted(
        part for part in (ROOT/'parts').glob('oomp_project_*') if part.is_dir() and filter_text in part.name)
    if seed is not None:
        random.Random(seed).shuffle(boards)
    if mode == 'match':
        report_dir = ROOT/'build/normalized_match'
        with queue_lock(report_dir):
            return run_match_queue(boards, checkpoints, report_dir, minutes, seed, force, single=board is not None)
    return logged_queue(boards, mode, checkpoints)


def logged_queue(boards, mode, checkpoints=None):
    failed = []
    counts = Counter()
    files = FileHashes()
    for index, part in enumerate(boards, 1):
        progress(f'[{index}/{len(boards)}] {part.name} | {mode}')
        code, status = run_logged_action(part, mode, checkpoints, files)
        counts['failed' if code else status or 'completed'] += 1
        if code:
            failed.append(part.name)
    skipped = counts['current'] + counts['skipped']
    progress(f"Finished {mode} | {counts['completed']} completed, {skipped} skipped, {counts['failed']} failed"
             f" | {counts['current']} already current, {counts['skipped']} missing prerequisites")
    for name in failed:
        progress(name, indent=4)
    return 1 if failed else 0


def run_match_queue(boards, checkpoints, report_dir, minutes, seed, force, *, single):
    files = FileHashes()
    jobs, failures, skipped = [], [], []
    groups = defaultdict(list)
    deadline = time.monotonic() + 60 * minutes if minutes is not None else math.inf
    if checkpoints:
        checkpoint_call(checkpoints.resume)
    for index, board in enumerate(boards):
        if time.monotonic() >= deadline:
            jobs.extend({'project': part.name, 'status': 'pending'} for part in boards[index:])
            break
        label = f'[{index + 1}/{len(boards)}] {board.name}'
        job = {'project': board.name}
        jobs.append(job)
        normalized = board/'oomp_normalized'
        converted = normalized/'original_converted'
        if not (normalized/'original/source_manifest.yaml').is_file():
            reason = 'Missing normalized source manifest'
        elif not (converted/'working.kicad_pcb').is_file():
            reason = 'Run action_convert_only.bat first'
        else:
            reason = None
        if reason:
            progress(f'{label} | skipped: {reason}')
            job.update(status='skipped', reason=reason)
            skipped.append({'project': board.name, 'stage': 'match', 'reason': reason})
            continue
        progress(f'{label} | match')
        code, status = run_logged_action(board, 'match', checkpoints, files, force=force)
        if not code:
            try:
                matches = load_json(normalized/MATCH_OUTPUTS[0])
                if not isinstance(matches, dict):
                    raise ValueError('Missing or invalid published matches')
                analysis = matched_analysis(board, converted, matches)
                evidence = read_evidence(analysis.parents[2], 'match')
            except (OSError, ValueError, KeyError, TypeError) as error:
                code, status = 1, f'Could not read published match evidence: {error}'
        if code:
            job.update(status='failed', error=status)
            failures.append({'project': board.name, 'stage': 'match', 'error': status})
            progress(f'{label} | failed: {status}')
            continue
        source = (normalized/MATCH_OUTPUTS[0]).relative_to(ROOT).as_posix()
        job.update(status=status or 'completed', match_summary=evidence['match_summary'], source=source,
                   outputs=[(normalized/name).relative_to(ROOT).as_posix() for name in MATCH_OUTPUTS])
        for issue in evidence['issues']:
            reference = {'project': board.name, 'source': source, **issue}
            groups[group_key(reference)].append(reference)

    counts = Counter(job['status'] for job in jobs)
    result_path = report_dir/'build_result.json'
    save_json(result_path, {'workflow': 'normalized_match', 'seed': seed, 'jobs': jobs, 'counts': dict(counts)})
    review = review_result(groups, {'match': counts['completed'] + counts['current']}, failures, skipped)
    review_path = report_dir/'quick_wins.json'
    save_json(review_path, review)
    ranked = review['quick_wins']
    progress(f'{len(ranked)} review groups | {sum(g["affected_references"] for g in ranked)} affected references | {review_path}')
    progress(f"Finished match | {counts['completed']} completed, {counts['current']} reused, "
             f"{counts['skipped']} skipped, {counts['failed']} failed, {counts['pending']} pending | {result_path}")
    return 1 if failures or not boards or (single and skipped) else 0


def run_action(board, mode, checkpoints=None, files=None, *, force=False):
    scratch = board/'data_not_in_git'
    with queue_lock(scratch):
        if mode == 'clear-match':
            return clear_matches(board)
        if mode == 'render':
            result = render_prepared_scene(board, scratch, files=files, force=force)
            if result == 'current':
                refresh_reference(board)
            if result != 'skipped':
                render_queue.complete(board)
            return result
        inputs = conversion_inputs(board) if mode in ('convert', 'full', 'setup') else None
        ledger = scratch/'published_sha256.json'
        if mode == 'match' and not force and match_is_current(board, files or FileHashes()):
            from boards.ingestion.processing.retention.lifecycle import settle
            settle(board,scratch)
            progress('Skipped matching | inputs unchanged and saved analysis available', indent=4)
            if checkpoints and load_json(ledger, {}).get('match_needs_checkpoint'):
                checkpoint_call(checkpoints.resume)
                record_stage_checkpoint(board, checkpoints, 'match_needs_checkpoint')
            return 'current'
        if mode == 'convert' and conversion_is_current(board, inputs):
            progress('Already converted | source hashes unchanged', indent=4)
            if not load_json(ledger).get('conversion_needs_checkpoint'):
                return 'current'
            progress('Conversion is complete | retrying the pending Git checkpoint', indent=4)
        else:
            if checkpoints:
                checkpoint_call(checkpoints.resume)
            build_action(board, mode, scratch, inputs, checkpoint_pending=bool(checkpoints))
            if mode in ('match', 'full', 'setup'):
                (scratch/MATCH_PENDING).unlink(missing_ok=True)
        if checkpoints:
            if mode == 'match':
                record_stage_checkpoint(board, checkpoints, 'match_needs_checkpoint')
            elif load_json(ledger).get('conversion_needs_checkpoint'):
                record_stage_checkpoint(board, checkpoints)
            else:
                checkpoint_call(checkpoints.record, board)


def save_studio_scene(assembly, scene):
    from kicad_agents.oomp_assembly import run_checked

    with activity('Preparing Blender studio scene', indent=4):
        run_checked([blender_executable(), '--background', '--factory-startup', '--python-exit-code', '1',
                     '--python', str(ROOT/'kicad_agents/blender_studio.py'), '--',
                     str(assembly), str(ROOT/'styles/blender_studio.json'), str(scene), '--save-scene'], 1800)
        if not scene.is_file() or not scene.stat().st_size:
            raise RuntimeError('Blender did not save the prepared scene')


def prepare_render_scene(board, run, analysis, models, changed, previous, files):
    from kicad_agents.oomp_assembly import export_assembly
    from kicad_agents.render_cache import cached_assembly

    scratch = run.parent
    normalized = board/'oomp_normalized'
    scene = scratch/'studio.blend'
    pcb = normalized/'original_converted/working.kicad_pcb'
    coverage = 'presentation/coverage.json'
    coverage_hash = files.get(normalized/coverage)
    glb = cached_assembly(scratch, previous, coverage_hash, files) if set(changed) <= {'studio'} else None
    if glb:
        progress('Reusing saved 3D assembly', indent=8)
    else:
        work = run/'workbook'
        data = work/'data'
        (data/'generated_data').mkdir(parents=True)
        shutil.copy2(pcb, data/'kicad_file.kicad_pcb')
        shutil.copy2(analysis, data/'generated_data/project.json')
        bindings = analysis.parents[1]/'blender/model_bindings.json'
        if bindings.is_file():
            (data/'blender').mkdir()
            shutil.copy2(bindings, data/'blender/model_bindings.json')
        with activity('Building 3D assembly from converted PCB and saved matches', indent=4):
            export_assembly(work, models, run/'cache')
        glb = run/'cache/assembly.glb'
        (run/'publish/presentation').mkdir(parents=True)
        shutil.copy2(data/'blender/coverage.json', run/'publish'/coverage)
        publish_outputs(board, run, (coverage,))
        coverage_hash = files.get(normalized/coverage)
    save_studio_scene(glb, run/'studio.blend')
    (run/'studio.blend').replace(scene)
    cache = {'assembly_path': glb.relative_to(scratch).as_posix(), 'assembly_hash': files.get(glb)}
    progress(f'Saved {scene}', indent=8)
    return cache, coverage_hash


def render_prepared_scene(board, scratch, *, files=None, force=False):
    from kicad_agents.oomp_assembly import run_checked
    from kicad_agents.render_cache import StaleMatches, render_inputs, existing_scene_matches

    files = files or FileHashes()
    scene = scratch/'studio.blend'
    state_path = scratch/'render_state.json'
    previous = load_json(state_path, {})
    normalized = board/'oomp_normalized'
    converted = normalized/'original_converted'
    pcb = converted/'working.kicad_pcb'
    report = normalized/'oomp/matches.json'
    image = 'presentation/images/pcb_studio.png'
    coverage = 'presentation/coverage.json'
    png = normalized/image
    scene_hash = files.get(scene) if scene.is_file() and scene.stat().st_size else None
    image_hash = files.get(png) if png.is_file() and png.stat().st_size else None
    coverage_hash = files.get(normalized/coverage)
    dependencies = {}
    run = None
    # A standalone Blender scene can be used even when there is no source workbook.
    standalone = (scene_hash and not pcb.exists() and not report.exists()
                  and not previous.get('inputs') and not (normalized/'original').exists())
    if standalone:
        if not (normalized/'presentation').is_dir():
            progress('Skipped render | missing presentation folder', indent=4)
            return 'skipped'
        inputs = {}
    else:
        for path in (pcb, report, ROOT/'styles/blender_studio.json', ROOT/'kicad_agents/blender_studio.py'):
            if not path.is_file() or not path.stat().st_size:
                progress(f'Skipped render | missing or empty input: {path}', indent=4)
                return 'skipped'
        matches = load_json(report)
        try:
            analysis = matched_analysis(board, converted, matches, files=files)
        except ValueError as error:
            progress(f'Skipped render | {error}', indent=4)
            return 'skipped'
        try:
            models = ensure_components()
            inputs, dependencies, paths, model_hashes = render_inputs(
                ROOT, pcb, analysis, matches, models, blender_executable(), find_kicad_cli(), files, previous)
        except StaleMatches as error:
            progress(f'Skipped render | {error}', indent=4)
            return 'skipped'
        pending = load_json(render_queue.ledger(board), {}).get(render_queue.PENDING)
        if not previous and scene_hash and coverage_hash and pending in (None, 'prepared scene'):
            paths.extend(map(Path, dependencies['paths']))
            published = load_json(scratch/'published_sha256.json', {}).get('presentation', {})
            if (published.get('coverage.json') == coverage_hash and
                    existing_scene_matches(scene, load_json(normalized/coverage), inputs, paths, model_hashes, matches)):
                previous = {'inputs': inputs, 'scene': scene_hash, 'coverage': coverage_hash}
                if (image_hash and image_hash == published.get('images/pcb_studio.png')
                        and png.stat().st_mtime_ns >= scene.stat().st_mtime_ns):
                    previous['image'] = image_hash
                    progress('Verified existing studio image and saved scene', indent=4)

        changed = [name for name, value in inputs.items() if previous.get('inputs', {}).get(name) != value]
        if not coverage_hash or previous.get('coverage') != coverage_hash:
            changed.append('coverage')
        if changed or not scene_hash:
            reason = ', '.join(changed) if changed else 'missing scene'
            progress(f'Preparing studio scene | {reason}', indent=4)
            run = Path(tempfile.mkdtemp(prefix='render-', dir=scratch))
            previous, coverage_hash = prepare_render_scene(board, run, analysis, models, changed, previous, files)
            scene_hash = files.get(scene)

    state = dict(previous, inputs=inputs, dependencies=dependencies, scene=scene_hash, coverage=coverage_hash)
    current = (not force and image_hash and previous.get('image') == image_hash
               and previous.get('scene') == scene_hash)
    if current:
        progress('Skipped Blender | scene inputs and published image unchanged', indent=4)
        if state != previous or not state_path.exists():
            save_json(state_path, state)
    else:
        # A failed render must leave the new scene reusable, without marking an old PNG current.
        state.pop('image', None)
        save_json(state_path, state)
        run = run or Path(tempfile.mkdtemp(prefix='render-', dir=scratch))
        with activity('Rendering studio image', indent=4):
            run_checked([blender_executable(), '--background', str(scene), '-o', str(run/'studio'),
                         '-F', 'PNG', '-f', '1'], 1800)
        rendered = run/'studio0001.png'
        from PIL import Image
        with Image.open(rendered) as result:
            result.verify()
        destination = run/'publish'/image
        destination.parent.mkdir(parents=True, exist_ok=True)
        rendered.replace(destination)
        publish_outputs(board, run, (image,))
        state['image'] = files.get(png)
        save_json(state_path, state)

    for name in ('original/source_manifest.yaml', *MATCH_OUTPUTS):
        if not (normalized/name).is_file():
            progress(f'Skipped README refresh | missing {name}', indent=4)
            return 'current' if current else None
    # Catalogue pages combine several generators with authored notes. Replace only
    # the match section and refresh the existing reference artwork in place.
    readme = board/'README.md'
    page = readme.read_text(encoding='utf-8') if readme.is_file() else ''
    if '<!-- square:start -->' in page and '## Component matching' in page:
        from boards.build.matches.working import refresh_matches
        refresh_matches(board, include_studio=True)
        if not current:
            refresh_reference(board)
        return 'current' if current else None
    if current:
        content = board_readme(normalized/'original', normalized, load_json(normalized/coverage))
        readme = board/'README.md'
        if not readme.exists() or readme.read_text(encoding='utf-8') != content:
            with tempfile.TemporaryDirectory(dir=scratch) as tmp:
                (Path(tmp)/'publish').mkdir()
                publish_board_readme(board, Path(tmp))
        return 'current'
    publish_board_readme(board, run)


def refresh_cad_record(board):
    from boards.definitions.working import definition_path
    if definition_path(board.parents[1], board.name).is_file():
        from boards.cad.record.working import refresh
        with activity('Updating CAD evidence in the board definition', indent=4):
            refresh(board)


def refresh_reference(board):
    from boards.definitions.working import definition_path
    if definition_path(board.parents[1],board.name).is_file():
        from boards.presentation.working import generate
        with activity('Refreshing dimensions, connectors and printable board sheets', indent=4):
            generate(board)
            from boards.documentation.working import update
            update(board)


def publish_board_readme(board, run):
    normalized = board/'oomp_normalized'
    converted = normalized/'original_converted'
    matches = load_json(normalized/'oomp/matches.json')
    if matches is None:
        from boards.definitions.working import definition_path
        if definition_path(board.parents[1],board.name).is_file():
            refresh_reference(board)
            return
        raise ValueError('Match results missing. Run action_match_only.bat for this board first.')
    coverage = load_json(normalized/'presentation/coverage.json')
    if coverage is None and 'analysis_sha256' not in matches and converted.is_dir():
        # Compatibility with the first normalized full build.
        try:
            analysis = matched_analysis(board, converted, matches, with_coverage=True)
        except ValueError:
            pass
        else:
            coverage = load_json(analysis.parents[1]/'blender/coverage.json')
    with activity('Refreshing board README from published files', indent=4):
        content = board_readme(normalized/'original', normalized, coverage)
        (run/'publish/README.md').write_text(content, encoding='utf-8')
        publish_outputs(board, run, ('README.md',))
        refresh_reference(board)


def stage_conversion(board, run, inputs):
    """Keep validated imported IDs stable when promoting a reference build to a full build."""
    saved = load_json(board/'data_not_in_git/published_sha256.json', {})
    previous = saved.get('original_converted')
    source = board/'oomp_normalized/original_converted'
    if (previous and saved.get('conversion_inputs') == inputs
            and conversion_is_current(board, inputs) and inventory(source) == previous):
        staged = run/'publish/original_converted'
        shutil.copytree(source, staged)
        if inventory(staged) != previous:
            raise RuntimeError('Converted sources changed while staging')
        progress('Reusing verified conversion | source and converted hashes unchanged', indent=4)
        return staged
    return convert_sources(board, run, inputs)


def build_action(board, mode, scratch, inputs, checkpoint_pending=False):
    from boards.ingestion.processing.retention import lifecycle
    normalized = board/'oomp_normalized'
    run = lifecycle.start(board, scratch)
    publish = run/'publish'
    publish.mkdir()
    progress(f'Working files: {run}', indent=4)
    converted = normalized/'original_converted'
    if mode in ('full', 'convert', 'setup'):
        if mode == 'setup':
            (scratch/'studio.blend').unlink(missing_ok=True)
        converted = stage_conversion(board, run, inputs) if mode == 'full' else convert_sources(board, run, inputs)
        if mode == 'convert':
            publish_outputs(board, run, ('original_converted',), inputs=inputs, checkpoint_pending=checkpoint_pending)
            lifecycle.finish(board, run, mode)
            refresh_cad_record(board)
            return

    if mode == 'readme':
        publish_board_readme(board, run)
        lifecycle.finish(board, run, mode)
        return

    work = prepare_workbook(board, run, converted)
    models = ensure_components()
    if mode in ('full', 'setup'):
        progress(f'Blender: {blender_executable()} | Model library: {models}', indent=4)
        if not models.is_dir():
            raise ValueError(f'Missing electronics model library: {models}')
    if mode == 'render':
        matches = load_json(normalized/'oomp/matches.json')
        if matches is None:
            raise ValueError('Match results missing. Run action_match_only.bat for this board first.')
        analysis = matched_analysis(board, converted, matches)
        generated = work/'data/generated_data'
        generated.mkdir()
        shutil.copy2(analysis, generated/'project.json')
        with activity('Drawing the front and back from saved matches', indent=4):
            render_board_faces(work)
    run_stages(work, run, models, mode)
    if mode == 'setup':
        scene = run/'studio.blend'
        save_studio_scene(run/'cache'/work.name/'assembly.glb', scene)
    with activity('Publishing ' + mode + ' outputs', indent=4):
        if mode in ('full', 'setup'):
            collect_outputs(board, run, work)
            publish_outputs(board, run, inputs=inputs, render_action=mode)
            refresh_reference(board)
            if mode == 'setup':
                scene.replace(scratch/'studio.blend')
                (scratch/'render_state.json').unlink(missing_ok=True)
            lifecycle.finish(board, run, mode)
            return
        if mode == 'match':
            collect_matches(publish, work)
            publish_outputs(board, run, MATCH_OUTPUTS, checkpoint_pending=checkpoint_pending,
                            render_action=mode)
            lifecycle.finish(board, run, mode)
            reason = load_json(render_queue.ledger(board)).get(render_queue.PENDING)
            progress(f'Queued for rendering | {reason}' if reason else
                     'No render queued | placement decisions unchanged', indent=4)
            refresh_cad_record(board)
            return
        names = ('presentation',)
        for name in names:
            if (normalized/name).is_dir():
                shutil.copytree(normalized/name, publish/name)
            else:
                (publish/name).mkdir()
        shutil.copytree(work/'images', publish/'presentation/images', dirs_exist_ok=True)
        shutil.copy2(work/'data/blender/coverage.json', publish/'presentation/coverage.json')
        publish_outputs(board, run, names)
        publish_board_readme(board, run)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('board', nargs='?', help='Board folder name under parts, or all (default for matching)')
    action = parser.add_mutually_exclusive_group()
    action.add_argument('--action', choices=('full', 'setup', 'convert', 'match', 'clear-match', 'render', 'readme'), default='full')
    action.add_argument('--match-only', action='store_true', help='Extract and match normalized boards')
    parser.add_argument('--filter', default='', help='Match board folders containing this text')
    parser.add_argument('--seed', type=int, help='Shuffle the matching order with this seed')
    parser.add_argument('--work-minutes', type=float, help='Time available to start matching boards')
    parser.add_argument('--force', action='store_true', help='Rebuild existing match results')
    parser.add_argument('--github-checkpoints', action=argparse.BooleanOptionalAction, default=False,
                        help='Commit and push to origin/main after each 100 distinct completed boards')
    args = parser.parse_args()
    mode = 'match' if args.match_only else args.action
    if args.board is None:
        if mode != 'match':
            parser.error('Pass a board folder or all')
        args.board = 'all'
    if (args.filter or args.seed is not None or args.work_minutes is not None or args.force) and mode != 'match':
        parser.error('Queue options apply only to matching')
    if args.filter and args.board != 'all':
        parser.error('Pass a board folder or use --filter')
    if args.work_minutes is not None and (not math.isfinite(args.work_minutes) or args.work_minutes <= 0):
        parser.error('--work-minutes must be positive and finite')
    if args.board == 'all' and mode == 'convert' and args.github_checkpoints:
        raise SystemExit(conversion_queue())
    if args.board == 'all' and mode == 'render':
        boards = sorted(part for part in (ROOT/'parts').glob('oomp_project_*') if part.is_dir())
        pending, others = render_queue.partition(boards)
        progress(f'Checking {len(pending)} queued boards first, then {len(others)} other boards')
        raise SystemExit(logged_queue(pending + others, mode))
    all_matches = args.board == 'all' and mode in ('match', 'clear-match')
    if not all_matches and (not args.board.startswith('oomp_project_') or Path(args.board).name != args.board):
        parser.error('Expected a single project folder name')
    board = ROOT/'parts'/args.board
    if not all_matches and not board.is_dir():
        parser.error(f'Missing board folder for {args.board}')
    if mode == 'render':
        raise SystemExit(logged_queue([board], mode))
    if mode not in ('match', 'clear-match', 'render') and not (board/'oomp_normalized/original/source_manifest.yaml').is_file():
        parser.error(f'Missing source manifest for {args.board}')
    from kicad_agents.board_checkpoints import BoardCheckpoints
    checkpoints = checkpoint_call(BoardCheckpoints, ROOT) if args.github_checkpoints and mode not in ('clear-match', 'render') else None
    if mode == 'match':
        raise SystemExit(match_queue(mode, checkpoints, board=None if all_matches else board,
                                     filter_text=args.filter, minutes=args.work_minutes, seed=args.seed, force=args.force))
    if all_matches:
        raise SystemExit(match_queue(mode, checkpoints))
    run_action(board, mode, checkpoints)


if __name__ == '__main__':
    main()

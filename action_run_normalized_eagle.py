"""Build a single normalized Eagle workbook using the existing board stages."""
import argparse
import hashlib
import shutil
import subprocess
import tempfile
from pathlib import Path

import yaml

from project_config import ROOT, CONFIG
from kicad_agents.kicad_cli import find_kicad_cli, supports_project_import
from kicad_agents.normalized_readme import board_readme
from kicad_agents.oomp_assembly import blender_executable
from kicad_agents.project_git_action import referenced_sheets
from kicad_agents.review_log import print_match_report, read_evidence
from kicad_agents.work_queue import activity, load_json, progress, queue_lock, run_queue, save_json
from kicad_agents.workbook_stages import WorkbookStages


def checksum(file):
    with file.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def inventory(directory):
    return {p.relative_to(directory).as_posix(): checksum(p)
            for p in directory.rglob('*') if p.is_file()}


def prepare_board(board, run, cli):
    original = board / 'oomp_normalized/original'
    manifest = yaml.safe_load((original/'source_manifest.yaml').read_bytes())
    records = {row['path']: row['sha256'] for row in manifest['files']}
    if manifest['format'] != 'eagle':
        raise ValueError('This launcher requires a normalized Eagle design')
    for name in ('working.brd', 'working.sch'):
        if checksum(original/name) != records[name]:
            raise ValueError(f'Source differs from migration manifest: {original/name}')
        progress(f'Verified {name} | SHA-256 {records[name]}', indent=8)
    converted = run/'publish/original_converted'
    converted.mkdir(parents=True)
    command = [str(cli), 'import', '--output', str(converted/'working'),
               str(original/'working.brd'), str(original/'working.sch')]
    with activity('Importing the Eagle PCB and schematic together', indent=4):
        progress(subprocess.list2cmdline(command), indent=8)
        subprocess.run(command, cwd=converted, check=True)
    for ext in ('kicad_pro', 'kicad_pcb', 'kicad_sch'):
        if not (converted/f'working.{ext}').stat().st_size:
            raise ValueError(f'Empty imported {ext}')
    work = run/'workbook'
    data = work/'data'
    shutil.copytree(converted, data)
    for ext in ('kicad_pro', 'kicad_pcb', 'kicad_sch'):
        (data/f'working.{ext}').rename(data/f'kicad_file.{ext}')
    for sheet in referenced_sheets(converted/'working.kicad_sch'):
        target = data/'kicad_file_sheets'/sheet.relative_to(converted)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(sheet, target)
    for suffix in ('.brd', '.sch'):
        shutil.copy2(original/('working'+suffix), data/('source_eagle'+suffix))
    settings = yaml.safe_load((board/'working.yaml').read_bytes())
    settings['project_file_basename'] = 'working'
    (work/'working.yaml').write_text(yaml.safe_dump(settings), encoding='utf-8')
    return work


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
    project = load_json(generated/'project.json')
    save_json(oomp/'matches.json', {
        'catalogue_sha256': checksum(ROOT/'component_catalog/manifest.json'),
        'references': {c['reference']: c['oomp'] for c in project['components']}})
    shutil.copytree(data/'production_auto_generate', oomp/'production')
    presentation = publish/'presentation'
    presentation.mkdir()
    shutil.copy2(work/'board_explorer.html', presentation/'board_explorer.html')
    shutil.copy2(data/'interactivehtmlbom/ibom.html', presentation/'ibom.html')
    shutil.copytree(work/'images', presentation/'images')
    shutil.copytree(generated/'src', presentation/'data/generated_data/src')
    shutil.copy2(generated/'unmatched_parts.json', presentation/'unmatched_parts.json')
    save_json(presentation/'part_counts.json', project['summary'])
    (publish/'README.md').write_text(board_readme(board/'oomp_normalized/original', publish,
                                      load_json(data/'blender/coverage.json')), encoding='utf-8')


def publish_outputs(board, run, published=('original_converted', 'oomp', 'presentation', 'README.md')):
    normalized = board/'oomp_normalized'
    destinations = {name: (board if name == 'README.md' else normalized)/name for name in published}
    def digest(path):
        return inventory(path) if path.is_dir() else checksum(path)

    hashes = board/'data_not_in_git/published_sha256.json'
    previous = load_json(hashes, {})
    for name in published:
        path = destinations[name]
        if path.exists() and digest(path) != previous.get(name):
            raise RuntimeError(f'Existing output has local changes: {path}. New output is in {run / "publish"}')
    current = {**previous, **{name: digest(run/'publish'/name) for name in published}}
    backup = run/'previous'
    backup.mkdir()
    moved, installed = [], []
    try:
        for name in published:
            path = destinations[name]
            if path.exists():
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('board', help='Folder name of a migrated Eagle board under parts')
    identifier = parser.parse_args().board
    if not identifier.startswith('oomp_project_') or Path(identifier).name != identifier:
        parser.error('Expected a single project folder name')
    board = ROOT/'parts'/identifier
    if not (board/'oomp_normalized/original/source_manifest.yaml').is_file():
        parser.error(f'Missing source manifest for {identifier}')
    scratch = board/'data_not_in_git'
    with queue_lock(scratch):
        cli = find_kicad_cli()
        models = (ROOT/CONFIG['component_sync_source']/'parts').resolve()
        progress(f'KiCad: {cli} | Blender: {blender_executable()} | Model library: {models}', indent=4)
        if not models.is_dir() or not supports_project_import(cli):
            raise RuntimeError('The full build needs the electronics parts checkout and KiCad CLI project import')
        run = Path(tempfile.mkdtemp(prefix='run-', dir=scratch))
        progress(f'Working files: {run}', indent=4)
        work = prepare_board(board, run, cli)
        cache = run/'cache'
        graph = WorkbookStages(cache, models, regenerate_pngs=True).make(['docs','images','ibom','production','blender'])

        def record_stage(directory, event, record):
            if event['stage'] == 'match' and event['status'] == 'ran':
                evidence = read_evidence(directory, 'match')
                save_json(run/'match_report.json', evidence)
                print_match_report(evidence)

        result = run_queue([work], graph, cache, seed=42, on_result=record_stage)
        save_json(run/'build_result.json', result)
        if result['failures'] or result['pending']:
            raise SystemExit(f'Build incomplete. See {run/"build_result.json"}')
        with activity('Collecting and publishing CAD, presentations and production files', indent=4):
            collect_outputs(board, run, work)
            publish_outputs(board, run)


if __name__ == '__main__':
    main()

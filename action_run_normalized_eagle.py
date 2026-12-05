"""Build a normalized board or refresh one set of published outputs."""
import argparse
import hashlib
import shutil
import subprocess
import tempfile
from pathlib import Path

import yaml

from project_config import ROOT, CONFIG, COMPONENT_PARTS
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


def convert_sources(board, run):
    original = board / 'oomp_normalized/original'
    manifest = yaml.safe_load((original/'source_manifest.yaml').read_bytes())
    records = {row['path']: row['sha256'] for row in manifest['files']}
    converted = run/'publish/original_converted'
    converted.mkdir(parents=True)
    for name in records:
        relative = Path(name)
        if relative.anchor or '..' in relative.parts or not (original/name).resolve().is_relative_to(original.resolve()):
            raise ValueError(f'Invalid source manifest path: {name}')
        if checksum(original/name) != records[name]:
            raise ValueError(f'Source differs from migration manifest: {original/name}')
        progress(f'Verified {name} | SHA-256 {records[name]}', indent=8)
    if manifest['format'] == 'kicad' and 'working.kicad_pcb' in records:
        for name in records:
            (converted/name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(original/name, converted/name)
        progress('Copied verified native KiCad sources', indent=8)
        return converted
    if manifest['format'] != 'eagle' or not {'working.brd', 'working.sch'} <= records.keys():
        raise ValueError('Conversion requires a KiCad PCB or a paired Eagle board and schematic')
    cli = find_kicad_cli()
    if not supports_project_import(cli):
        raise RuntimeError('Eagle conversion requires KiCad CLI project import')
    command = [str(cli), 'import', '--output', str(converted/'working'),
               str(original/'working.brd'), str(original/'working.sch')]
    with activity('Importing the Eagle PCB and schematic together', indent=4):
        progress(subprocess.list2cmdline(command), indent=8)
        subprocess.run(command, cwd=converted, check=True)
    for ext in ('kicad_pro', 'kicad_pcb', 'kicad_sch'):
        if not (converted/f'working.{ext}').stat().st_size:
            raise ValueError(f'Empty imported {ext}')
    return converted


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
        target = data/'kicad_file_sheets'/sheet.relative_to(converted)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(sheet, target)
    for suffix in ('.brd', '.sch'):
        source = board/'oomp_normalized/original'/('working'+suffix)
        if source.is_file():
            shutil.copy2(source, data/('source_eagle'+suffix))
    settings = yaml.safe_load((board/'working.yaml').read_bytes())
    settings['project_file_basename'] = 'working'
    (work/'working.yaml').write_text(yaml.safe_dump(settings), encoding='utf-8')
    return work


def collect_matches(publish, work):
    generated = work/'data/generated_data'
    project = load_json(generated/'project.json')
    save_json(publish/'oomp/matches.json', {
        'catalogue_sha256': checksum(ROOT/'component_catalog/manifest.json'),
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


def matched_analysis(board, converted, matches, *, with_coverage=False):
    """Find the exact local analysis behind the published reference report."""
    digest = checksum(converted/'working.kicad_pcb')
    if matches.get('pcb_sha256', digest) != digest:
        raise ValueError('The converted board changed. Run action_match_only.bat first.')
    scratch = board/'data_not_in_git'
    for project in sorted(scratch.glob('run-*/workbook/data/generated_data/project.json'),
                          key=lambda path: path.stat().st_mtime_ns, reverse=True):
        if with_coverage and not (project.parents[1]/'blender/coverage.json').is_file():
            continue
        if matches.get('analysis_sha256'):
            if checksum(project) == matches['analysis_sha256']:
                return project
        else:
            # Workbooks published before individual actions have no analysis digest.
            pcb = project.parents[1]/'kicad_file.kicad_pcb'
            if pcb.is_file() and checksum(pcb) == digest:
                rows = load_json(project)['components']
                if {c['reference']: c['oomp'] for c in rows} == matches['references']:
                    return project
    raise ValueError('Saved match analysis missing. Run action_match_only.bat for this board first.')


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
    if mode == 'full':
        graph = stages.make(['docs', 'images', 'ibom', 'production', 'blender'])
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


def run_action(board, mode, checkpoints=None):
    scratch = board/'data_not_in_git'
    if checkpoints:
        checkpoints.resume()
    with queue_lock(scratch):
        build_action(board, mode, scratch)
        if checkpoints:
            checkpoints.record(board)


def build_action(board, mode, scratch):
    normalized = board/'oomp_normalized'
    run = Path(tempfile.mkdtemp(prefix='run-', dir=scratch))
    publish = run/'publish'
    publish.mkdir()
    progress(f'Working files: {run}', indent=4)
    converted = normalized/'original_converted'
    if mode in ('full', 'convert'):
        converted = convert_sources(board, run)
        if mode == 'convert':
            publish_outputs(board, run, ('original_converted',))
            return

    if mode in ('render', 'readme'):
        matches = load_json(normalized/'oomp/matches.json')
        if matches is None:
            raise ValueError('Match results missing. Run action_match_only.bat for this board first.')
    if mode == 'readme':
        coverage = load_json(normalized/'presentation/coverage.json')
        if coverage is None and 'analysis_sha256' not in matches and converted.is_dir():
            # Compatibility with the first normalized full build.
            try:
                analysis = matched_analysis(board, converted, matches, with_coverage=True)
            except ValueError:
                pass
            else:
                coverage = load_json(analysis.parents[1]/'blender/coverage.json')
        with activity('Writing the board overview from published outputs', indent=4):
            (publish/'README.md').write_text(board_readme(normalized/'original', normalized,
                                                         coverage), encoding='utf-8')
        publish_outputs(board, run, ('README.md',))
        return

    work = prepare_workbook(board, run, converted)
    models = (ROOT/CONFIG['component_sync_source']/'parts').resolve()
    if mode in ('full', 'render'):
        progress(f'Blender: {blender_executable()} | Model library: {models}', indent=4)
        if not models.is_dir():
            raise ValueError(f'Missing electronics model library: {models}')
    if mode == 'render':
        analysis = matched_analysis(board, converted, matches)
        generated = work/'data/generated_data'
        generated.mkdir()
        shutil.copy2(analysis, generated/'project.json')
        with activity('Drawing the front and back from saved matches', indent=4):
            render_board_faces(work)
    run_stages(work, run, models, mode)
    with activity('Publishing ' + mode + ' outputs', indent=4):
        if mode == 'full':
            collect_outputs(board, run, work)
            publish_outputs(board, run)
            return
        names = ('oomp', 'presentation') if mode == 'match' else ('presentation',)
        for name in names:
            if (normalized/name).is_dir():
                shutil.copytree(normalized/name, publish/name)
            else:
                (publish/name).mkdir()
        if mode == 'match':
            collect_matches(publish, work)
        else:
            shutil.copytree(work/'images', publish/'presentation/images', dirs_exist_ok=True)
            shutil.copy2(work/'data/blender/coverage.json', publish/'presentation/coverage.json')
        publish_outputs(board, run, names)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('board', help='Board folder name under parts')
    parser.add_argument('--action', choices=('full', 'convert', 'match', 'render', 'readme'), default='full')
    parser.add_argument('--github-checkpoints', action='store_true',
                        help='Commit and push to origin/main after each 100 distinct completed boards')
    args = parser.parse_args()
    if not args.board.startswith('oomp_project_') or Path(args.board).name != args.board:
        parser.error('Expected a single project folder name')
    board = ROOT/'parts'/args.board
    if not (board/'oomp_normalized/original/source_manifest.yaml').is_file():
        parser.error(f'Missing source manifest for {args.board}')
    from kicad_agents.board_checkpoints import BoardCheckpoints
    run_action(board, args.action, BoardCheckpoints(ROOT) if args.github_checkpoints else None)


if __name__ == '__main__':
    main()

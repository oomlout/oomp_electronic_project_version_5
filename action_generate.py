"""Populate and build projects using the selected read-only electronics checkout."""
import argparse
import json
from pathlib import Path
import os
import sys
import yaml
from project_config import ROOT, PROJECT_PARTS, COMPONENT_PARTS, PROJECT_URL

def attach_batch_console():
    # KiCad's Windows venv can launch pythonw, which drops console streams.
    # Redirected streams already work and must continue to go to their caller.
    if os.name != 'nt' or (sys.stdout is not None and sys.stderr is not None):
        return
    import ctypes
    kernel = ctypes.windll.kernel32
    if not kernel.GetConsoleCP() and not kernel.AttachConsole(-1):
        return
    for name in ('stdout', 'stderr'):
        if getattr(sys, name) is None:
            setattr(sys, name, open('CONOUT$', 'w', encoding='utf-8', buffering=1))

def project_identifier(option):
    return '_'.join(str(option.get(f'taxonomy_{i}', '')).strip().replace(' ', '_').replace('.', '_')
                    for i in range(1,16) if option.get(f'taxonomy_{i}'))

def finalize_record(data, identifier):
    data.update(name=identifier,id=identifier,name_space=identifier.replace('_',' '))
    for key in list(data):
        if key.startswith('oomlout_') and 'roboclick' in key: data.pop(key)
    for key in ['link_github','link_main','link_redirect']:
        data[key]=PROJECT_URL+'/tree/main/parts/'+identifier
    data['generation_command']='python action_generate.py --filter '+identifier
    return data

def write_record(path, record):
    content = yaml.safe_dump(record, sort_keys=True, allow_unicode=True)
    if not path.exists() or path.read_text(encoding='utf-8') != content:
        path.write_text(content, encoding='utf-8')


def navigation_fields(record):
    return [record.get('name_readable'), *[record.get(f'taxonomy_{i}') for i in range(1, 16)]]


def populate(filter_text='', navigation_changes=None, *, identifiers=None):
    from boards.population.working import populate as populate_boards
    return populate_boards(ROOT, PROJECT_PARTS, filter_text, navigation_changes, identifiers=identifiers)


def build(directory, *, refresh=False, production=False, images=False, ibom=False, regenerate_pngs=False):
    from kicad_agents.project_readme_action import compile_project_part, _project_sources_ready
    from kicad_agents.web_manifest_action import build_web_manifest
    metadata=yaml.safe_load((directory/'working.yaml').read_text(encoding='utf-8'))
    details={**metadata,'directory':str(directory),'parts_directory':str(COMPONENT_PARTS),
             'regenerate_pngs':regenerate_pngs}
    if refresh:
        from kicad_agents.project_git_action import refresh_project_files
        refresh_project_files(details)
    if not _project_sources_ready(directory):
        raise RuntimeError('Missing project inputs or upstream error: '+directory.name)
    compile_project_part(details)
    generate_assets(details, ibom=ibom, images=images, production=production)
    build_web_manifest(details)


def generate_assets(details, *, ibom=False, images=False, production=False):
    directory = Path(details['directory'])
    if ibom:
        from kicad_agents.interactive_html_bom_action import generate_interactive_html_bom
        generate_interactive_html_bom(details)
        status=yaml.safe_load((directory/'data/interactivehtmlbom/generation_status.yaml').read_text())
        if status.get('status') not in ('complete','success','generated'):
            raise RuntimeError('InteractiveHtmlBom did not succeed: '+str(status))
    if images:
        from kicad_agents.project_images_action import render_project_images
        if render_project_images(details) is None:
            raise RuntimeError('Project image rendering did not complete')
    if production:
        from kicad_agents.kicad_project_action import convert_project
        from kicad_agents.production_jlc_agent import generate_jlc_production_files
        if convert_project(details) is None:
            raise RuntimeError('Project conversion did not complete')
        result=generate_jlc_production_files(details)
        if result is None:
            raise RuntimeError('Production generation did not complete')

def main():
    attach_batch_console()
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--filter',default='')
    p.add_argument('--status', action='store_true', help='Show saved stage counts and recent completions, including during an active run')
    p.add_argument('--review-log', action='store_true', help='Export outstanding matches and model gaps ranked across completed workbooks')
    p.add_argument('--populate-only',action='store_true')
    p.add_argument('--refresh-sources',action='store_true')
    p.add_argument('--production',action='store_true')
    p.add_argument('--images',action='store_true')
    p.add_argument('--ibom',action='store_true')
    p.add_argument('--regenerate-pngs',action='store_true')
    from kicad_agents.workbook_stages import DEPS, WorkbookStages
    from kicad_agents.project_stages import ProjectStages, workbook
    from kicad_agents.work_queue import activity, progress, print_checkpoint_status, queue_lock, run_queue, save_json, load_json, FileHashes
    from project_config import ensure_components
    import math
    import secrets

    p.add_argument('--stage', choices=DEPS, action='append', help='Run a stage and its prerequisites; repeatable')
    p.add_argument('--blender', action='store_true', help='Add the matched OOMP studio render')
    p.add_argument('--model-parts', type=Path, help='Electronics parts directory for Blender')
    p.add_argument('--replay', type=Path, help='Repeat the board and stage order in a previous build report')
    p.add_argument('--seed', type=int, help='Seed the weighted order of boards')
    p.add_argument('--work-minutes', type=float, help='Time available to start jobs; the current job finishes')
    p.add_argument('--force', action='store_true', help='Rebuild the selected stages and prerequisites')
    p.add_argument('--github-checkpoints', action=argparse.BooleanOptionalAction, default=False,
                   help='Commit and push each group of 100 completed boards to origin/main')
    args = p.parse_args()
    cache = ROOT/'build/workbooks'
    from kicad_agents.review_log import export_review, log_job
    if args.review_log:
        with activity('Ranking review items from saved checkpoints'):
            export_review(ROOT/'report', cache, PROJECT_PARTS)
        return
    if args.status:
        print_checkpoint_status(cache, args.filter)
        return
    if args.work_minutes is not None and (not math.isfinite(args.work_minutes) or args.work_minutes <= 0):
        p.error('--work-minutes must be positive and finite')
    previous_run = load_json(args.replay.resolve()) if args.replay else None
    if args.replay and (not previous_run or 'jobs' not in previous_run):
        p.error('Replay requires a staged build report')
    if previous_run:
        args.filter = previous_run.get('filter', '')
    model_parts = (args.model_parts or COMPONENT_PARTS).resolve()
    os.chdir(ROOT)
    from kicad_agents.board_checkpoints import BoardCheckpoints
    checkpoints = BoardCheckpoints(ROOT) if args.github_checkpoints else None
    if checkpoints:
        checkpoints.resume()
    with queue_lock(cache):
        navigation_changes = set()
        with activity(f'Preparing project records | selection: {args.filter or "all workbooks"}'):
            selected = populate(args.filter, navigation_changes)
        if not selected:
            raise SystemExit('No matching project definitions')
        from action_generate_navigation import generate
        from action_generate_usage import generate_usage
        with activity(f'Checking metadata and navigation for {len(selected)} workbooks'):
            index_state = load_json(cache/'publication.json', {})
            files = FileHashes()
            metadata = {board.name: files.get(board/'working.yaml') for board in selected}
            changed = [board for board in selected if index_state.get(board.name, {}).get('metadata') != metadata[board.name]]
            for board in changed:
                record = yaml.safe_load((board/'working.yaml').read_text(encoding='utf-8'))
                fields = navigation_fields(record)
                leaf = ROOT/'navigation'/Path(*[str(v) for v in fields[1:] if v][:-1])/'README.md'
                previous = index_state.get(board.name, {}).get('navigation', fields)
                if fields != previous or not leaf.is_file():
                    navigation_changes.add(board.name)
        if navigation_changes or not (ROOT/'navigation/README.md').exists():
            with activity('Updating navigation pages'):
                generate()
        if args.populate_only:
            with activity('Updating the component usage index'):
                generate_usage(selected)
            if checkpoints:
                for board in selected:
                    checkpoints.record(board)
            return
        defaults = ['docs', 'images', 'ibom', 'production', 'blender'] if args.work_minutes else ['docs']
        requested = list(args.stage or defaults)
        for enabled, stage in [(args.production, 'production'), (args.images, 'images'),
                               (args.ibom, 'ibom'), (args.blender, 'blender')]:
            if enabled:
                requested.append(stage)
        if previous_run:
            requested = previous_run['requested']
        if any(stage not in ('extract', 'ibom') for stage in requested):
            progress(f'Reading OOMP components from {ensure_components()}')
        if args.refresh_sources:
            from kicad_agents.project_git_action import refresh_project_files
            for board in selected:
                with activity(f'Refreshing upstream sources for {board.name}'):
                    details = yaml.safe_load((board/'working.yaml').read_text(encoding='utf-8'))
                    refresh_project_files({**details, 'directory': str(board)})
        # Explicit upstream refresh writes directly to the original workbook layout.
        builder = WorkbookStages if args.refresh_sources else ProjectStages
        stages = builder(cache, model_parts, args.regenerate_pngs).make(requested)
        seed = previous_run['seed'] if previous_run else args.seed
        if seed is None:
            seed = secrets.randbits(63)
        progress(f'Loading queue checkpoints | seed {seed}')
        force = stages if args.force else (['docs', 'images'] if args.regenerate_pngs else [])
        rebuilt = set()

        def stage_finished(board, event, record):
            log_job(ROOT/'report', board, event, record)
            if checkpoints:
                if event['status'] == 'ran':
                    rebuilt.add(board)
                if event['stage'] == 'manifest' and event['status'] in ('ran', 'current') and board in rebuilt:
                    checkpoints.record(board)

        report = run_queue(selected, stages, cache, seed=seed, minutes=args.work_minutes, force=force,
                           replay=previous_run['jobs'] if previous_run else None,
                           on_result=stage_finished)
        report.update(requested=requested, filter=args.filter)
        save_json(ROOT/'report/build_result.json', report)
        # Keep the publication checkpoint separate so an interrupted publication is retried.
        updates = []
        from kicad_agents.workbook_stages import PROJECT
        for board in selected:
            project_file = (board if args.refresh_sources else workbook(board))/PROJECT
            # A light timestamp check avoids rereading every saved extraction.
            stat = project_file.stat() if project_file.is_file() else None
            marker = [stat.st_size, stat.st_mtime_ns] if stat else None
            previous = index_state.get(board.name, {})
            nav = previous.get('navigation')
            if nav is None or metadata[board.name] != previous.get('metadata'):
                nav = navigation_fields(yaml.safe_load((board/'working.yaml').read_text(encoding='utf-8')))
            entry = {'metadata': metadata[board.name], 'project': marker, 'navigation': nav}
            if entry != index_state.get(board.name):
                updates.append(board)
                index_state[board.name] = entry
        if updates or not (ROOT/'usage/index.json').exists():
            with activity('Updating the component usage index'):
                generate_usage(updates)
        research_path = ROOT/'report/matching_research.json'
        if updates or not research_path.exists():
            from kicad_agents.match_research import update_research
            with activity('Updating the matching research report'):
                update_research(research_path, updates or selected)
        save_json(cache/'publication.json', index_state)
        if 'match' in stages or 'assembly' in stages or report['failures']:
            with activity('Ranking outstanding matches and model gaps'):
                export_review(ROOT/'report', cache, PROJECT_PARTS)
        ran = sum(job['status'] == 'ran' for job in report['jobs'])
        reused = sum(job['status'] == 'current' for job in report['jobs'])
        progress(f"{ran} completed, {reused} reused, {len(report['skipped'])} boards skipped, {len(report['failures'])} failed, "
                 f"{report['pending']} pending (including {len(report['blocked'])} blocked). "
                 f"Report: {ROOT/'report/build_result.json'}")
        if report['failures']:
            raise SystemExit(1)

if __name__ == '__main__':
    main()

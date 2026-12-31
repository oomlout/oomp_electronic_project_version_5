"""Run the staged generator on both migrated boards and original workbooks."""
from pathlib import Path
import shutil
import tempfile

from .work_queue import MissingPrerequisite, load_json, progress, queue_lock, save_json
from .workbook_stages import GENERATED, PCB, WorkbookStages


WORK = Path('data_not_in_git/run-generate/workbook')


def workbook(board):
    return board / WORK if (board / 'oomp_normalized').is_dir() else board


def evidence_path(board, relative):
    """Explicit source refreshes and migrated builds can coexist."""
    original = board / relative
    staged = board / WORK / relative
    saved = board / 'data_not_in_git/analysis/workbook' / relative
    return max((p for p in (staged, saved, original) if p.is_file()),
               key=lambda p: p.stat().st_mtime_ns, default=original)


def prepare(board, files):
    from action_run_normalized_eagle import prepare_workbook
    from .project_git_action import MissingSheetError

    base = board / 'oomp_normalized'
    original = base / 'original'
    converted = base / 'original_converted'
    if not (original / 'source_manifest.yaml').is_file():
        raise MissingPrerequisite('Missing normalized source manifest')
    pcb = converted / 'working.kicad_pcb'
    if not pcb.is_file() or not pcb.stat().st_size:
        if not any((original / name).is_file() for name in ('working.brd', 'working.kicad_pcb')):
            raise MissingPrerequisite('No source PCB saved for this project')
        raise MissingPrerequisite('Missing converted PCB. Run action_convert_only.bat for this board.')

    work = board / WORK
    scratch = board / 'data_not_in_git'
    inputs = [board / 'working.yaml', original / 'working.brd', original / 'working.sch']
    inputs.extend(p for p in converted.rglob('*') if p.is_file())
    hashes = {p.relative_to(board).as_posix(): files.get(p) for p in inputs}
    if (load_json(work.parent / 'sources.json') == hashes
            and files.get(work / PCB) == files.get(pcb) and (work / 'working.yaml').is_file()):
        return
    with queue_lock(scratch):
        with tempfile.TemporaryDirectory(dir=scratch) as temp:
            try:
                staged = prepare_workbook(board, Path(temp), converted)
            except MissingSheetError as exc:
                raise MissingPrerequisite(str(exc)) from exc
            if work.exists():
                # Keep the previous analysis available to the standalone render action.
                archived = Path(tempfile.mkdtemp(dir=scratch, prefix='run-'))
                work.rename(archived / 'workbook')
            work.parent.mkdir(exist_ok=True)
            staged.rename(work)
            save_json(work.parent / 'sources.json', hashes)
    progress('Prepared workbook from oomp_normalized/original_converted', indent=8)


def artifacts(work, stages):
    """Map only selected stage products into the public board layout."""
    data = work / 'data'
    if 'docs' in stages:
        yield work / 'board_explorer.html', 'presentation/board_explorer.html'
        for path in (work / GENERATED / 'src').rglob('*'):
            if path.is_file():
                yield path, 'presentation/' + path.relative_to(work).as_posix()
    if 'images' in stages:
        for view in ('front', 'back', 'isometric', '3d_populated'):
            filename = f'images/pcb_{view}.png'
            yield work / filename, 'presentation/' + filename
    if 'ibom' in stages:
        yield data / 'interactivehtmlbom/ibom.html', 'presentation/ibom.html'
    if 'assembly' in stages:
        yield data / 'blender/coverage.json', 'presentation/coverage.json'
    if 'blender' in stages:
        yield work / 'images/pcb_studio.png', 'presentation/images/pcb_studio.png'
    if 'production' in stages:
        for folder, prefix in [(data / 'oomp_design', 'oomp/'),
                               (data / 'production_auto_generate', 'oomp/production/')]:
            for path in folder.rglob('*'):
                if path.is_file():
                    yield path, prefix + path.relative_to(folder).as_posix()
        for item in data.iterdir():
            if item.suffix == '.kicad_sym':
                yield item, 'oomp/' + item.name
            elif item.suffix == '.pretty':
                for path in item.rglob('*'):
                    if path.is_file():
                        yield path, 'oomp/' + path.relative_to(data).as_posix()


def publish(board, work, stages):
    from action_run_normalized_eagle import (MATCH_OUTPUTS, collect_matches, publish_board_readme,
                                             publish_outputs)
    scratch = board / 'data_not_in_git'
    with queue_lock(scratch), tempfile.TemporaryDirectory(dir=scratch) as temp:
        run = Path(temp)
        destination = run / 'publish'
        destination.mkdir()
        names = []
        if 'match' in stages:
            collect_matches(destination, work)
            names.extend(MATCH_OUTPUTS)
        for source, name in artifacts(work, stages):
            target = destination / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
            names.append(name)
        if names:
            publish_outputs(board, run, tuple(names))
        if 'match' in stages or ('ibom' in stages and all(
                (board / 'oomp_normalized' / n).is_file() for n in MATCH_OUTPUTS)):
            publish_board_readme(board, run)


class ProjectStages(WorkbookStages):
    """Keep queue IDs and Git checkpoints on the original parts directory."""

    def target(self, board):
        work = workbook(board)
        cache = self.cache if work == board else work.parent / 'cache'
        return WorkbookStages(cache, self.model_parts, self.regenerate_pngs), work

    def inputs(self, name, board, files):
        stages, work = self.target(board)
        if work != board and name == 'extract':
            prepare(board, files)
        values = stages.inputs(name, work, files)
        if work != board and name == 'manifest':
            from project_config import ROOT
            values['selected'] = list(self.selected)
            from boards.definitions.working import definition_path
            source = definition_path(board.parents[1],board.name)
            if source.is_file():
                values["definition"] = files.get(source)
                for recipe in sorted((ROOT/"boards").rglob("working.py")):
                    values[str(recipe)] = files.get(recipe)
            for path in (Path(__file__), ROOT / 'config/holders.yaml', ROOT / 'kicad_agents/normalized_readme.py',
                         work / GENERATED / 'project.json', work / GENERATED / 'unmatched_parts.json'):
                values[str(path)] = files.get(path)
            for source, target in artifacts(work, self.selected):
                values[target] = files.get(source)
        return values

    def outputs(self, name, board):
        stages, work = self.target(board)
        outputs = stages.outputs(name, work)
        if name == 'manifest' and work != board:
            from action_run_normalized_eagle import MATCH_OUTPUTS
            base = board / 'oomp_normalized'
            outputs.extend(base / target for _, target in artifacts(work, self.selected))
            if 'match' in self.selected:
                outputs.extend(base / path for path in MATCH_OUTPUTS)
                outputs.append(board / 'README.md')
                manifest = base / "generated_reference.json"
                if manifest.is_file():
                    outputs.extend([manifest, board/"README_AI.md"])
                    outputs.extend(base/"presentation"/p for p in load_json(manifest)["files"])
        return outputs

    def execute(self, name, board):
        stages, work = self.target(board)
        stages.execute(name, work)
        if work != board and name == 'manifest':
            if 'match' in self.selected:
                # The standalone match action checks the fingerprints alongside
                # this exact analysis before reusing a previous extraction.
                jobs = load_json(self.cache / board.name / 'jobs.json')
                save_json(stages.cache / work.name / 'jobs.json',
                          {key: jobs[key] for key in ('extract', 'match')})
            publish(board, work, self.selected)

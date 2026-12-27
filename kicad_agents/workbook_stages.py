"""Inputs, outputs and entry points for a single board workbook."""
from dataclasses import dataclass
from functools import partial
from pathlib import Path
import shutil

import yaml

from project_config import COMPONENT_PARTS, COMPONENT_INDEX, ROOT, component_artwork
from action_sync_component_catalog import matching_index
from .work_queue import load_json, save_json
from .kicad_cli import find_kicad_cli
from . import workbook_readme

GENERATED = Path('data/generated_data')
PROJECT = GENERATED / 'project.json'
PCB = Path('data/kicad_file.kicad_pcb')
DEPS = {'extract': (), 'match': ('extract',), 'docs': ('match',),
        'images': ('docs',), 'ibom': ('extract',), 'production': ('match',),
        'assembly': ('match',), 'blender': ('assembly',)}
CODE = {
    'extract': ['kicad_processing_agent', 'sexpr', 'geometry', 'pcb_copper'],
    'match': ['kicad_processing_agent', 'oomp_matching_agent', 'pad_registration', 'project_readme_action'],
    'docs': ['project_readme_action', 'project_summary_agent', 'project_html_agent', 'schematic_svg',
             'pcb_copper', 'browser_research_agent', 'project_review_agent'],
    'images': ['project_images_action', 'kicad_cli'],
    'ibom': ['interactive_html_bom_action', 'kicad_cli'],
    'production': ['kicad_project_action', 'kicad_library_agent', 'kicad_pcb_compare',
                   'kicad_sexpr', 'kicad_validation_agent', 'production_jlc_agent', 'oomp_matching_agent', 'sexpr'],
    'assembly': ['oomp_assembly', 'pad_registration', 'kicad_sexpr', 'kicad_cli'],
    'blender': ['blender_studio'],
    'manifest': ['web_manifest_action'],
}


@dataclass
class Stage:
    dependencies: tuple
    inputs: object
    outputs: object
    execute: object


class WorkbookStages:
    def __init__(self, cache, model_parts=None, regenerate_pngs=False):
        self.cache = cache
        self.model_parts = model_parts
        self.regenerate_pngs = regenerate_pngs

    def make(self, requested):
        names = set()
        def include(name):
            if name not in names:
                names.add(name)
                for dep in DEPS[name]:
                    include(dep)
        for name in requested:
            include(name)
        graph = {name: DEPS[name] for name in DEPS if name in names}
        graph['manifest'] = tuple(graph)
        self.selected = tuple(graph)
        return {name: Stage(deps, partial(self.inputs, name), partial(self.outputs, name),
                            partial(self.execute, name)) for name, deps in graph.items()}

    def outputs(self, name, board):
        cache = self.cache / board.name
        outputs = {
            'extract': [cache / 'extracted.json'],
            'match': [PROJECT, GENERATED/'project.yaml', GENERATED/'generated_manifest.json',
                      GENERATED/'summary.yaml', GENERATED/'unmatched_parts.json', GENERATED/'unmatched_parts.yaml',
                      GENERATED/'mounting_holes.json', GENERATED/'mounting_holes.yaml'],
            'docs': ['README.md', 'board_explorer.html', GENERATED/'project_summary_data.json',
                     GENERATED/'browser_research_queue.yaml', GENERATED/'src/board.svg'],
            'images': [f'images/pcb_{view}.png' for view in ('front', 'back', 'isometric', '3d_populated')],
            'ibom': ['data/interactivehtmlbom/ibom.html', 'data/interactivehtmlbom/generation_status.yaml'],
            'production': ['data/oomp_design/conversion_report.json', 'data/production_auto_generate/gerbers_jlc.zip',
                           'data/production_auto_generate/bom_jlc.csv', 'data/production_auto_generate/cpl_jlc.csv'],
            'assembly': [cache/'assembly.glb', 'data/blender/coverage.json'],
            'blender': ['images/pcb_studio.png'],
            'manifest': ['web.yaml'],
        }
        paths = [board / path for path in outputs[name]]
        if name == 'match':
            manifest = load_json(board/GENERATED/'generated_manifest.json', {})
            reference_files = ('component.json', 'component.yaml', 'schematic/working.yaml',
                               'schematic/size.yaml', 'pcb/working.yaml', 'pcb/size.yaml', 'oomp/match.yaml')
            for ref in manifest.get('component_directories', []):
                paths.extend(board/GENERATED/'components'/ref/file for file in reference_files)
        if name == 'production':
            production = board/'data/production_auto_generate'
            audit = production/'data/manifest.json'
            paths.extend([audit, audit.with_suffix('.yaml'), audit.with_name('generation_status.yaml')])
            paths.extend(production/item['path'] for item in load_json(audit, {}).get('files', []))
        return paths

    def inputs(self, name, board, files):
        cache = self.cache / board.name
        paths = [Path(__file__), ROOT/'project_config.json', ROOT/'project_config.py']
        paths.extend(ROOT/'kicad_agents'/f'{module}.py' for module in CODE[name])
        values = {}
        if name == 'extract':
            values['legacy_modules'] = True
        if name == 'manifest' and (board/workbook_readme.SETTINGS).is_file():
            paths.extend([board/workbook_readme.SETTINGS, board/workbook_readme.COVERAGE,
                          ROOT/workbook_readme.TEMPLATE, Path(workbook_readme.__file__),
                          ROOT/'kicad_agents/project_summary_agent.py', board/GENERATED/'project_summary_data.json'])
            for asset in (workbook_readme.RENDER, workbook_readme.EXPLORER, workbook_readme.IBOM):
                values[asset.as_posix()] = (board/asset).is_file()
        if name in ('extract', 'production', 'ibom', 'assembly'):
            paths.extend([board/PCB, board/'data/kicad_file.kicad_sch', board/'data/kicad_file.kicad_pro',
                          board/'data/error.txt', *sorted((board/'data/kicad_file_sheets').glob('**/*.kicad_sch'))])
        if name in ('match', 'docs', 'production', 'manifest'):
            paths.append(board/'working.yaml')
        if name in ('match', 'docs', 'production'):
            matching_index()
            paths.append(COMPONENT_INDEX)
        if name == 'match':
            if (board/'working.yaml').is_file() and 'project_board_features:' in (board/'working.yaml').read_text(encoding='utf-8'):
                paths.append(ROOT/'boards/cad/features/working.py')
            paths += [cache/'extracted.json', ROOT/'component_taxonomy.py', ROOT/'working_oomp_populate_category.py']
        if name in ('docs', 'production', 'assembly'):
            paths.append(board/PROJECT)
        if name == 'docs':
            ids = {item.get('oomp', {}).get('oomp_id') for item in load_json(board/PROJECT, {}).get('components', [])} - {None, ''}
            for identifier in sorted(ids):
                for filename in ('working_svg_assembly.svg', 'working_svg_square_pins.svg',
                                 'working_svg_assembly_pins.svg', 'working_svg_outline.svg'):
                    paths.append(component_artwork(COMPONENT_PARTS, identifier, filename))
            paths += [ROOT/'styles/style_project_summary.yaml', ROOT/'source_file/template_jinja/project_summary/working.md.j2',
                      board/GENERATED/'project_style_override.yaml']
        if name == 'ibom':
            from .interactive_html_bom_action import INTERACTIVE_HTML_BOM_SCRIPT, _candidate_python_executables
            paths.extend(p for p in INTERACTIVE_HTML_BOM_SCRIPT.parent.rglob('*')
                         if p.is_file() and '__pycache__' not in p.parts)
            paths.extend(p for p in _candidate_python_executables() if p.is_file())
        if name in ('images', 'production', 'assembly', 'ibom'):
            cli = find_kicad_cli()
            paths.append(Path(shutil.which(cli) or cli))
        if name == 'production':
            metadata = yaml.safe_load((board/'working.yaml').read_text(encoding='utf-8')) or {}
            for field in ('production_board_source', 'production_oomp_metadata_board'):
                if metadata.get(field):
                    paths.append(board/metadata[field])
        if name == 'images':
            paths += [board/PCB, board/GENERATED/'src/board.png', board/GENERATED/'src/board_bottom.png']
        if name == 'assembly':
            from .oomp_assembly import model_inputs
            paths.extend(model_inputs(board, self.model_parts))
        if name == 'blender':
            from .oomp_assembly import blender_executable
            paths += [cache/'assembly.glb', Path(blender_executable()), ROOT/'styles/blender_studio.json']
        if name == 'manifest':
            paths.append(ROOT/'config_web_manifest.yaml')
            # The web manifest lists names and URLs. Changing image pixels leaves that inventory current.
            from .web_manifest_action import _load_config, inventory_paths
            import hashlib
            config = _load_config(None)
            listing = hashlib.sha256()
            for path in inventory_paths(board, config['output_filename'], config):
                listing.update(path.relative_to(board).as_posix().encode() + b'\0')
            values['workbook inventory'] = listing.hexdigest()
        for path in paths:
            values[str(path)] = files.get(path)
        return values

    def execute(self, name, board):
        from .project_readme_action import _project_sources_ready, match_project_part, document_project_part
        if not _project_sources_ready(board):
            raise RuntimeError(f'Missing project inputs or upstream error: {board.name}')
        cache = self.cache / board.name
        data = board/GENERATED
        details = yaml.safe_load((board/'working.yaml').read_text(encoding='utf-8')) or {}
        details.update(directory=str(board), parts_directory=str(COMPONENT_PARTS), regenerate_pngs=self.regenerate_pngs)
        if name == 'extract':
            from .kicad_processing_agent import extract_project
            result = extract_project(board, data)
            if result is None:
                raise RuntimeError('Board extraction failed')
            save_json(cache/'extracted.json', result)
        elif name == 'match':
            match_project_part(details, load_json(cache/'extracted.json'))
        elif name == 'docs':
            document_project_part(details, load_json(board/PROJECT))
        elif name in ('ibom', 'production', 'images'):
            from action_generate import generate_assets
            generate_assets(details, ibom=name=='ibom', production=name=='production', images=name=='images')
        elif name == 'assembly':
            from .oomp_assembly import export_assembly
            export_assembly(board, self.model_parts, cache)
        elif name == 'blender':
            from .oomp_assembly import render_studio
            render_studio(board, cache)
        elif name == 'manifest':
            from .web_manifest_action import build_web_manifest
            # A render or BOM may finish after docs, or run on its own.
            summary = data/'project_summary_data.json'
            if (board/workbook_readme.SETTINGS).is_file() and summary.is_file():
                from .project_summary_agent import write_project_readme
                write_project_readme(board, load_json(summary))
            build_web_manifest(details)

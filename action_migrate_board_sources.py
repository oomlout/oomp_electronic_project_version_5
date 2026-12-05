"""Copy legacy board inputs into a new, previously absent normalized parts tree.

Default: python action_migrate_board_sources.py --source parts_archive --destination parts
A failed migration leaves its temporary sibling for inspection and never publishes it.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import shutil
import tempfile

import yaml


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def verified_copy(source, target, board):
    if not source.resolve().is_relative_to(board) or source.resolve() != source:
        raise ValueError(f'Unexpected linked input: {source}')
    if target.exists():
        raise FileExistsError(f'Duplicate source destination: {target}')
    target.parent.mkdir(parents=True, exist_ok=True)
    before = digest(source)
    shutil.copyfile(source, target)
    if digest(target) != before or digest(source) != before:
        raise IOError(f'File changed during copy: {source}')
    return before


def inputs(board):
    data = board / 'data'
    snapshot = data / 'original'

    def saved(name):
        for folder in (data, snapshot):
            if (folder / name).is_file():
                return folder / name
        return None

    eagle = [(saved('source_eagle' + ext), Path('working' + ext)) for ext in ('.brd', '.sch')]
    if any(source for source, _ in eagle):
        return 'eagle', [(source, target) for source, target in eagle if source]

    selected = []
    for ext in ('.kicad_pcb', '.kicad_sch', '.kicad_pro'):
        source = saved('kicad_file' + ext)
        if source:
            selected.append((source, Path('working' + ext)))
    if not selected:
        return 'missing', []
    for name in ('fp-lib-table', 'sym-lib-table'):
        if source := saved(name):
            selected.append((source, Path(name)))
    for source in sorted(data.iterdir()):
        if source.is_dir() and (source.name == 'kicad_file_sheets' or source.suffix == '.pretty'):
            base = source if source.name == 'kicad_file_sheets' else data
            extension = '*.kicad_sch' if base == source else '*.kicad_mod'
            selected.extend((f, f.relative_to(base)) for f in sorted(source.rglob(extension)))
        elif source.is_file() and (source.suffix in ('.kicad_sym', '.kicad_dru', '.kicad_wks', '.lib', '.dcm')
                                   or source.suffix == '.kicad_sch' and source.name != 'kicad_file.kicad_sch'):
            target = 'working.kicad_dru' if source.name == 'kicad_file.kicad_dru' else source.name
            selected.append((source, Path(target)))
    return 'kicad', selected


def migrate_board(board, destination):
    if board.resolve() != board or (board / 'oomp_normalized').exists():
        raise ValueError(f'Expected a legacy board: {board}')
    meta = board / 'working.yaml'
    verified_copy(meta, destination / meta.name, board)
    settings = yaml.safe_load(meta.read_bytes()) or {}
    original = destination / 'oomp_normalized/original'
    original.mkdir(parents=True)
    fmt, sources = inputs(board)
    files = []
    for source, relative in sources:
        checksum = verified_copy(source, original / relative, board)
        files.append({'archive_path': source.relative_to(board).as_posix(),
                      'path': relative.as_posix(), 'sha256': checksum})
    names = {f['path'] for f in files}
    warnings = []
    if fmt == 'missing':
        warnings.append('No saved board design found; source acquisition required.')
    else:
        pcb, sch = (('working.brd', 'working.sch') if fmt == 'eagle'
                    else ('working.kicad_pcb', 'working.kicad_sch'))
        if pcb not in names:
            warnings.append('No saved board layout.')
        if sch not in names:
            warnings.append('No saved schematic.')
    if fmt == 'kicad' and settings.get('project_source_format') == 'eagle':
        warnings.append('Declared Eagle source unavailable; preserved the saved KiCad design.')
    if (board / 'data/error.txt').is_file():
        warnings.append('Legacy source acquisition recorded an error; see archived data/error.txt.')
    if fmt == 'kicad':
        for name in sorted(names):
            f = original / name
            if f.suffix == '.kicad_sch':
                refs = re.findall(r'\(property\s+"Sheet\s*file"\s+"([^"]+)"', f.read_text(encoding='utf-8-sig'), re.I)
            elif name in ('fp-lib-table', 'sym-lib-table'):
                refs = re.findall(r'\$\{KIPRJMOD\}/([^")]+)', f.read_text(encoding='utf-8-sig'))
            else:
                continue
            for ref in sorted(set(refs)):
                target = (f.parent / ref).resolve()
                if not target.is_relative_to(original) or not target.exists():
                    warnings.append(f'{name}: unavailable local dependency {ref}')
    manifest = {'format': fmt, 'upstream_repository': settings.get('project_git_url'),
                'upstream_ref': settings.get('project_git_ref'), 'upstream_design': settings.get('project_file_path'),
                'files': files, 'warnings': warnings}
    (original / 'source_manifest.yaml').write_text(yaml.safe_dump(manifest, sort_keys=False), encoding='utf-8')
    return fmt, len(files), warnings


def migrate(source, destination):
    source, destination = source.resolve(strict=True), destination.resolve()
    if destination.exists() or source.is_relative_to(destination) or destination.is_relative_to(source):
        raise ValueError('Use a new destination outside the existing parts tree.')
    boards = sorted(source.iterdir())
    if not boards or any(not b.is_dir() or not (b / 'working.yaml').is_file() for b in boards):
        raise ValueError('Expected board folders containing working.yaml')
    temporary = Path(tempfile.mkdtemp(prefix=destination.name + '.partial-', dir=destination.parent))
    formats, warnings, file_count = Counter(), {}, 0
    for index, board in enumerate(boards, 1):
        fmt, count, notes = migrate_board(board, temporary / board.name)
        formats[fmt] += 1
        file_count += count
        if notes:
            warnings[board.name] = notes
        if index % 100 == 0:
            print(f'{index}/{len(boards)} boards verified', flush=True)
    if destination.exists():
        raise FileExistsError(destination)
    temporary.rename(destination)
    return {'boards': len(boards), 'formats': dict(formats), 'source_files': file_count, 'warnings': warnings}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=Path('parts_archive'))
    parser.add_argument('--destination', type=Path, default=Path('parts'))
    args = parser.parse_args()
    print(json.dumps(migrate(args.source, args.destination), indent=2))

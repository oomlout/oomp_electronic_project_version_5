"""Package only the self-contained browser pages, without CAD/build caches."""
from pathlib import Path
import sys
import shutil
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from project_config import BOARD_VIEWER_ROUTES, ROOT

def package(destination):
    destination=Path(destination).resolve()
    if destination.exists():
        raise FileExistsError('Use a new output directory: '+str(destination))
    files = {Path(name): ROOT/name for name in ('index.html', '.nojekyll', 'usage/index.html', 'usage/index.json')}
    for board in sorted((ROOT/'parts').glob('oomp_project_*')):
        for filename, route in BOARD_VIEWER_ROUTES.items():
            source = board/'oomp_normalized/presentation'/filename
            if not source.is_file():
                source = board/route
            if source.is_file():
                files[board.relative_to(ROOT)/route] = source
    total=sum(path.stat().st_size for path in files.values())
    if total>950_000_000:
        raise RuntimeError('Browser pages exceed the 950 MB publication budget; review hosting before adding more pages')
    for relative, source in files.items():
        if source.is_symlink() or not source.resolve().is_relative_to(ROOT):
            raise ValueError('Unexpected linked file: '+str(source))
        target=destination/relative
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(source,target)
    print(f'Packaged {len(files)} browser files ({total:,} bytes)')

if __name__=='__main__':
    package(ROOT/'build/pages')

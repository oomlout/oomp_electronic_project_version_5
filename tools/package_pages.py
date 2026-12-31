"""Publish functional block viewers and usage navigation without per-board downloads."""
from pathlib import Path
import sys
import shutil
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from project_config import ROOT

LIMIT = 950_000_000


def package(destination):
    destination=Path(destination).resolve()
    if destination.exists():
        raise FileExistsError('Use a new output directory: '+str(destination))
    files = {Path(name): ROOT/name for name in ('index.html', '.nojekyll', 'usage/index.html', 'usage/index.json')}
    if (ROOT/'tools/pages_404.html').is_file():
        files[Path('404.html')] = ROOT/'tools/pages_404.html'
    for board in sorted((ROOT/'parts').glob('oomp_project_*')):
        route = 'functional_blocks.html'
        source = board/'oomp_normalized/presentation'/route
        if not source.is_file():
            source = board/route
        if source.is_file():
            files[board.relative_to(ROOT)/route] = source
    catalogue=ROOT/'report/functional_blocks/harvest/catalogue/web'
    squares=ROOT/'boards/functional_blocks/squares'
    if (squares/'index.html').is_file():
        public=Path('functional_blocks/squares')
        for name in ('index.html','viewer.js','style.css'):
            files[public/name]=squares/name
        files[public/'index.js']=ROOT/'report/functional_blocks/squares/index.js'
        files[public/'examples.html']=ROOT/'report/functional_blocks/proposals/patterns/explorer.html'
    for script in catalogue.rglob('*.js'):
        files[Path('functional_blocks/catalogue')/script.relative_to(catalogue)]=script
    for loader in (catalogue/'loaders').glob('*.html'):
        files[Path('parts')/loader.stem/'functional_blocks.html']=loader
    explorer=ROOT/'report/functional_blocks/index.html'
    if explorer.is_file():
        files[Path('functional_blocks/index.html')]=explorer
    for page in sorted((ROOT/'parts').glob('functional_block*/index.html')):
        files[page.relative_to(ROOT)]=page
    # Preserve the published pilot URLs after relocating their viewers.
    registry=ROOT/'config/functional_blocks/example_numbers.json'
    if registry.exists():
        import json
        aliases={path:name for name,path in json.loads(registry.read_bytes()).items()}
        for page in (ROOT/'parts').glob('functional_block*/example/example_*/index.html'):
            name=aliases[page.parent.relative_to(ROOT/'parts').as_posix()]
            files[Path('parts')/name/'index.html']=page
    for source in files.values():
        if source.is_symlink() or not source.resolve().is_relative_to(ROOT):
            raise ValueError('Unexpected linked file: '+str(source))
    total = sum(source.stat().st_size for source in files.values())
    print(f'Pages inputs: {len(files):,} files, {total:,} / {LIMIT:,} bytes', flush=True)
    if total > LIMIT:
        raise RuntimeError(f'Pages exceed the publication budget by {total-LIMIT:,} bytes')
    for relative, source in files.items():
        target=destination/relative
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(source,target)
    print(f'Packaged {len(files)} browser files ({total:,} bytes)')

if __name__=='__main__':
    package(ROOT/'build/pages')

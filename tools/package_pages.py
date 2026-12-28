"""Package only the self-contained browser pages, without CAD/build caches."""
from pathlib import Path
import gzip
import base64
import sys
import shutil
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from project_config import BOARD_VIEWER_ROUTES, ROOT

LIMIT = 950_000_000


def compact_explorer(data):
    """Lossless, inline transport for the largest legacy viewers on Pages only."""
    compressed = gzip.compress(data, compresslevel=2, mtime=0)
    payload = base64.b64encode(compressed)
    return b"""<!doctype html><html lang="en"><meta charset="utf-8">
<title>Opening board explorer</title>
<body><p id="loading">Opening the board explorer. Requires JavaScript and a browser with gzip decompression.</p>
<script>
(async () => {
  const raw=atob('""" + payload + b"""');
  const bytes=new Uint8Array(raw.length);
  for(let i=0;i<raw.length;i++) bytes[i]=raw.charCodeAt(i);
  const stream=new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'));
  const html=await new Response(stream).text();
  document.open();
  document.write(html);
  document.close();
})().catch(() => {document.getElementById('loading').textContent =
  'Could not open this board. Use a browser with gzip decompression support.';});
</script></body></html>"""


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
    sizes={k:v.stat().st_size for k,v in files.items()}
    total=sum(sizes.values())
    compacted={}
    for rel in sorted(sizes,key=sizes.get,reverse=True):
        if total<=LIMIT:
            break
        if rel.name=='board_explorer.html':
            data=compact_explorer(files[rel].read_bytes())
            if len(data)<sizes[rel]:
                compacted[rel]=data
                total-=sizes[rel]-len(data)
    if total>LIMIT:
        raise RuntimeError('Browser pages exceed the 950 MB publication budget after compression')
    for relative, source in files.items():
        target=destination/relative
        target.parent.mkdir(parents=True,exist_ok=True)
        if relative in compacted:
            target.write_bytes(compacted[relative])
        else:
            shutil.copyfile(source,target)
    print(f'Compressed {len(compacted)} legacy explorers in publication copies')
    print(f'Packaged {len(files)} browser files ({total:,} bytes)')

if __name__=='__main__':
    package(ROOT/'build/pages')

import base64
import gzip
import json
import re
from pathlib import Path

from boards.functional_blocks.common.working import ROOT, LIB, REPORT, read
from tools import package_pages
from boards.functional_blocks.examples.working import folder as block_folder,lookup


def contents(path):
    markup=path.read_text(encoding='utf8')
    assert 'src="http' not in markup
    return json.loads(markup.split('<script id="payload" type="application/json">')[1].split('</script>')[0])


def test_interactive_designs():
    data=contents(REPORT/'index.html')
    parts=ROOT/'parts'
    assigned=[b for b in data['blocks'] if b['part']]
    assert len(assigned)==65
    assert len(set(b['board'] for b in assigned))==10
    assert all(b['image'] and len(b['bounds'])==4 for b in data['blocks'])
    records=read(LIB/'index.yaml')
    assert len(records['instances'])==len(assigned)
    assert not any('_layout_' in k for k in records['parts'])
    for b in assigned:
        folder=block_folder(b['part'])
        entry=read(folder/'working.yaml')
        assert any((b['board'],b['id'],b['layout'])==(o['board'],o['block'],o['layout']) for v in entry['layouts'] for o in v['occurrences'])
        assert entry['kind']=='example' and entry['legacy_id']==b['part']
        html=contents(folder/'index.html')
        assert any(bb['key']==b['key'] for bb in html['blocks'])
        assert any(bb['board']!=b['board'] and bb['group']==b['group'] for bb in html['blocks'])
        assert all(bb['group']==b['group'] for bb in html['blocks'])
        assert 'github.io' in (folder/'README.md').read_text(encoding='utf8')
        assert (folder.parent.parent/'README_AI.md').exists()
    serial=[b for b in assigned if b['key'] in ('dac161/B4','d44969/B4')]
    assert len(set(b['part'] for b in serial))==1
    assert serial[0]['part'].endswith('spar_14050')
    assert {b['layout'] for b in serial}=={'layout_001','layout_002'}
    pins=next(b for b in assigned if b['key']=='6afc22/B1')
    assert len([n for n in pins['children'] if n['module']=='pinout_stemma_qt_qwiic'])==2
    assert any('indicator_led_series'==n['module'] for b in assigned for n in b['children'])


def test_pages_offline_and_hosted_routes(tmp_path,monkeypatch):
    root=tmp_path/'source'
    paths=['.nojekyll','usage/index.html','usage/index.json','index.html',
           'report/functional_blocks/index.html','parts/functional_block_sample/index.html',
           'parts/oomp_project_a/oomp_normalized/presentation/functional_blocks.html']
    for name in paths:
        f=root/name
        f.parent.mkdir(parents=True,exist_ok=True)
        f.write_bytes(b'page')
    legacy=root/'parts/oomp_project_a/board_explorer.html'
    legacy.write_bytes(b'<!doctype html><title>original</title>'+b' '*20000)
    monkeypatch.setattr(package_pages,'ROOT',root)
    monkeypatch.setattr(package_pages,'LIMIT',2500)
    site=tmp_path/'site'
    package_pages.package(site)
    for page in ('parts/functional_block_sample/index.html','parts/oomp_project_a/functional_blocks.html','functional_blocks/index.html'):
        assert (site/page).read_bytes()==b'page'
    copied=(site/'parts/oomp_project_a/board_explorer.html').read_bytes()
    assert gzip.decompress(base64.b64decode(re.search(rb"atob\('([^']+)'",copied)[1]))==legacy.read_bytes()


def test_github_navigation_and_component_links():
    from project_config import COMPONENT_URL, PROJECT_URL
    from boards.functional_blocks.categories.working import category, levels
    from xml.etree import ElementTree
    import pymupdf as pdf

    data=contents(REPORT/'index.html')
    assert data['navigation']==PROJECT_URL.rstrip('/')+'/tree/main/navigation/'
    seen=set()
    for block in data['blocks']:
        path=block['levels']
        assert block['category']==category(block['path'])['category']
        family=block.get('family',path)
        if block['part']:
            assert block['address']==lookup()[block['part']]
            assert family==path[:len(family)] and len(family)<len(path)
            assert not ROOT.joinpath('navigation',*path[:len(family)+1]).exists()
        for i in range(1,len(family)+1):
            assert ROOT.joinpath('navigation',*path[:i],'README.md').is_file()
        for item in block['items']:
            part=item['oomp_id']
            candidate=item['candidate']
            assert not (part and candidate)
            seen.add('matched' if part else 'candidate' if candidate else 'unknown')
            assert item['url']==('https://oom.lt/'+(part or candidate) if part or candidate else None)
            assert item['github']==(COMPONENT_URL.rstrip('/')+'/tree/main/parts/'+part if part else None)
        if not block['part']:
            continue
        assert '_'.join(path)==block['part']
        folder=ROOT/'parts'/data['boards'][block['board']]['project']/'oomp_normalized/presentation'
        urls={url for _,url in levels(path)}
        svg=ElementTree.parse(folder/'functional_blocks.svg')
        assert urls<={el.get('href') for el in svg.iter('{http://www.w3.org/2000/svg}a')}
        for name,num in [('functional_blocks',0),('functional_block_details',int(block['id'][1:])-1)]:
            with pdf.open(folder/(name+'.pdf')) as doc:
                page=doc[num]
                assert block['part'] in page.get_text()
                assert urls<={link.get('uri') for link in page.get_links()}
    assert seen=={'matched','candidate','unknown'}


def test_current_module_folders_and_patterns():
    from boards.functional_blocks.examples.working import MAKERS
    from boards.functional_blocks.pattern_examples.working import tree
    members,_,direct=tree()
    keys={"_".join(p):p for p in members}
    from boards.functional_blocks.patterns.working import records
    from boards.functional_blocks.navigation.working import taxonomy

    current=set(read(LIB/'index.yaml')['parts'])
    table=records()
    extra=ROOT/'report/functional_blocks/harvest/catalogue/parts.json'
    import json
    catalogue=json.loads(extra.read_bytes()) if extra.exists() else {}
    superseded=extra.with_name('superseded.json')
    retired=read(superseded) if superseded.exists() else {}
    assert not set(retired).intersection(catalogue)
    for key,row in retired.items():
        assert row['status']=='superseded' and not row['examples']
        if key.startswith('functional_block') or row.get('path',[""])[-1] in MAKERS:
            assert not (ROOT/'parts'/key).exists()
        else:
            assert read(ROOT/'parts'/key/'working.yaml')==row
    from concurrent.futures import ThreadPoolExecutor
    def compare(item):
        key,row=item
        assert key=='_'.join(taxonomy(row)) and row['examples']
        if key.startswith('functional_block'):
            if row['kind']=='design':
                address=lookup()[key]
                example=json.loads((ROOT/'parts'/address/'working.yaml').read_bytes())
                assert example['kind']=='example' and example['legacy_id']==key
                bindings={(v['board'],v['block'],v['layout']) for layout in example['layouts'] for v in layout['occurrences']}
                assert {(x['board'],x['block'],x['layout']) for x in row['examples']}<=bindings
            else:
                assert (block_folder(key)/'working.yaml').is_file()
            return
        path=tuple(row["path"])
        if path[-1] in MAKERS:
            assert not (ROOT/'parts'/key).exists()
            assert not (ROOT/'navigation').joinpath(*path).exists()
            assert {x["board"] for x in row["examples"]}<={x["board"] for x in direct[path[:-1]] if x["vendor"]==path[-1]}
            return
        filename='catalogue.yaml' if key in table else 'working.yaml'
        record=json.loads((ROOT/'parts'/key/filename).read_bytes())
        assert record['id']==key and record['path']==row['path']
        assert record["board_count"]==len(members[path]) and record["example_count"]==len(direct.get(path,[]))
        assert {x["board"] for x in row["examples"]}<={x["board"] for x in members[path]}
    # Independent read-only checks. Propagate the first exception in inventory order.
    with ThreadPoolExecutor(max_workers=4) as workers:
        list(workers.map(compare,catalogue.items()))
    for prefix,expected in [('functional_block',current),('board_pattern',set(table))]:
        expected=expected|{k for k in catalogue.keys()|retired.keys() if k.startswith(prefix)}
        if prefix=='functional_block':
            expected={block_folder(k).name for k in expected if k not in retired and k not in lookup()}
        else:
            expected=set(keys)|{k for k,v in retired.items() if k.startswith(prefix) and v["path"][-1] not in MAKERS}
        assert {p.name for p in (ROOT/'parts').glob(prefix+'*') if p.is_dir()}==expected
    assert set(table['board_pattern']['children'])=={'board_pattern_sensor_breakout','board_pattern_mcu_breakout'}
    for key,row in table.items():
        assert read(ROOT/'parts'/key/'working.yaml')==row
        assert key=='_'.join(taxonomy(row))
        for file in (ROOT/'parts'/key/'README.md', ROOT.joinpath('navigation',*taxonomy(row),'README.md')):
            body=file.read_text(encoding='utf8')
            for link in re.findall(r'\]\(([^)]+)\)',body):
                if not link.startswith('https://'):
                    assert (file.parent/link.split('#',1)[0]).exists(),link
        if row['parent_id']:
            parent=table[row['parent_id']]
            assert set(parent['required'])<=set(row['required'])
            assert all(ex in parent['examples'] for ex in row['examples'])

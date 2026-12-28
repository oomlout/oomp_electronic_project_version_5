"""Generate a local self-contained viewer and a small hosted loader with on-demand comparisons."""
import json, html, base64, io
from pathlib import Path
import pymupdf as fitz
from PIL import Image
from project_config import PROJECT_URL, COMPONENT_URL
from ...categories.working import NAV_URL
from ..ledger.working import HERE, D, ROOT, encode

WEB=D/'web'
TEMPLATE=HERE/'viewer'


def script(data):
    return encode(data).decode().replace('<',r'\u003c').replace('>',r'\u003e')


def payload(d):
    from ...examples.working import lookup
    parts=d['components']
    cells=[]
    for b in d['blocks']:
        refs=[b['primary'],*b['supporting']]
        scope=b['units']
        items=[]
        for r in refs:
            c=parts[r]
            pins=[p for p in c['pins'] if r not in scope or p['unit'] in scope[r]]
            nums={p['pin'] for p in pins}
            items.append(dict(ref=r,value=c['value'],match=c.get('oomp_id'),candidate=c.get('candidate_id'),
                warning=c.get('match_warning'),
                pads=[[round(x,3) for x in p['xy_mm']+p['size_mm']+[p['angle']]] for p in c['pads'] if p['number'] in nums],
                pins=[[p['pin'],p['name'],p['net'],p.get('leaf',b['id'])] for p in pins],
                sheet=[[p['page'],*p['at_mm']] for p in c['placements'] if p.get('at_mm')]))
        path=b['design_path']
        if '_'.join(path)!=b['part_id']:
            path=path+[b['design_name']]
        nets=[]
        for n in b['terminals']:
            r=d.get('routing',{'routes':{}})
            info=r['routes'].get(r.get('aliases',{}).get(n,n),{})
            nets.append([n,b['ports'].get(n,[]),info.get('length_mm'),info.get('vias')])
        cells.append(dict(id=b['id'],title=b['label'],description=b['description'],path=path,role=b['category_path'],address=lookup().get(b['part_id']),
            color=b['color'],items=items,nets=nets,layout=b['layout'],signature=b['signatures']['circuit'],
            nested=b.get('children',b.get('nested',[]))))
    return dict(title=d['title'],short=d['short'],id=d['project_id'],pattern=d.get('pattern_path',[]),
        **({'sheetIndex':[[p['page'],p['source'],p['wires']] for p in d['evidence']['sheets']]}
            if len(d.get('evidence',{}).get('sheets',[]))>1 else {}),
        note=d['observations'],question=d['review_required'],issues=d.get('issues',[]),blocks=cells,
        outline=d.get('outline',[]),nav=NAV_URL,repo=PROJECT_URL.rstrip('/')+'/tree/main/parts/',
        **({'legacy':True} if d.get('evidence',{}).get('legacy') else {}),
        components=COMPONENT_URL.rstrip('/')+'/tree/main/parts/')


def sheets(d):
    path=ROOT/'parts'/d['project_id']/'oomp_normalized/mcp_assets/schematic/sheets.pdf'
    if d.get('evidence',{}).get('legacy'):
        path=D/'repair/exports'/d['short']/'sheets.pdf'
    if not path.exists():
        return {}
    result={}
    with fitz.open(path) as pdf:
        if d.get('schema')==2 and len(pdf)!=len(d['evidence']['sheets']):
            raise ValueError('schematic page count')
        for i,page in enumerate(pdf,1):
            scale=min(2,1300/page.rect.width)
            px=page.get_pixmap(matrix=fitz.Matrix(scale,scale),colorspace=fitz.csGRAY)
            stream=io.BytesIO()
            Image.frombytes('L',(px.width,px.height),px.samples).save(stream,'WEBP',quality=77)
            result[i]=[round(page.rect.width*25.4/72,3),round(page.rect.height*25.4/72,3),
                       base64.b64encode(stream.getvalue()).decode()]
    return result


def page(d,offline):
    title=html.escape(d['title'])
    root='../../../../report/functional_blocks/harvest/catalogue/web/' if offline else '../../functional_blocks/catalogue/'
    src='window.root='+script(root)+';window.pages={};window.pictures={};window.peers={};window.board='+script(d['short'])+';'
    if offline:
        viewer=(TEMPLATE/'viewer.js').read_text(encoding='utf8')
        if not d.get('evidence',{}).get('legacy'):
            viewer=viewer[:viewer.index(' // Legacy sheets begin')]+viewer[viewer.index(' // Legacy sheets end\n')+len(' // Legacy sheets end\n'):]
        src+=offline.decode()+'\n'+viewer.rstrip()
        content='<script>'+src+'</script>'
    else:
        content=f'<script>{src}</script><script src="{root}{d["short"]}.js"></script><script src="{root}viewer.js"></script>'
    return f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · OOMP</title><main></main>{content}</html>'


def exports(d):
    key=script(d['short'])
    board=('pages['+key+']='+script(payload(d))+';\n').encode()
    pic=('pictures['+key+']='+script(sheets(d))+';\n').encode()
    return board,pic,page(d,board+pic),page(d,None)

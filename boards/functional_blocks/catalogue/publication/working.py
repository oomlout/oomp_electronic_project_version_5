"""Local outputs and compact per-board search shards. Only the lead runs this module."""
from collections import defaultdict, Counter
from pathlib import Path
import re, io, csv, os, json
from PIL import Image, ImageDraw, ImageFont
from project_config import PAGES_URL
from ..ledger.working import D,ROOT,HERE,base,current,put,event,load,read,digest,check,hash_object,encode
from ..registry.working import allocate,pilots
from ..viewer.working import WEB, TEMPLATE, exports,script
from ..drawing.working import render

BEGIN='<!-- catalogue-blocks:start -->'
END='<!-- catalogue-blocks:end -->'


def marked(path,section):
    old=path.read_bytes() if path.exists() else b''
    check(old.count(BEGIN.encode())==old.count(END.encode())<=1,'managed region '+str(path))
    text=(BEGIN+'\n'+section.strip()+'\n'+END).encode()
    if BEGIN.encode() in old:
        a=old.index(BEGIN.encode())
        b=old.index(END.encode(),a)+len(END)
        return old[:a]+text+old[b:]
    return old+b'\n\n'+text+b'\n'


def search_rows(d):
    for b in d['blocks']:
        refs=[b['primary'],*b['supporting']]
        yield dict(analysis='parts/'+d['project_id']+'/oomp_normalized/analysis/functional_blocks.yaml',
            block=b['id'],board=d['short'],category=b['category'],components=[d['components'][r]['oomp_id'] or
            d['components'][r]['value'] or r for r in refs],layout=b['layout'],nets=list(b['terminals']),
            part=b['part_id'],path=b['category_path'],pattern=d['board_pattern'],project=d['project_id'],
            references=refs,role=b['label'],title=d['title'],review=d['review_status'],taxonomy=b['design_path'],
            pattern_path=d['pattern_path'],signatures=b['signatures'])


def generate(row,d,state):
    short=row['short']
    folder=base(row)
    pres=folder/'presentation'
    if row['wave']=='R':
        diag=load(D/'repair/diagnostic.json')[short]
        d['observations']=diag['observation']
        d['review_required']=diag['next_action']
        if short=='80114c':
            d['issues'].append('Legacy GND and /RESET terminal disagreement at J20 and S1')
        if d['evidence'].get('legacy'):
            d['review_required']='Review the recovered XML and PDF against the layout. Legacy unit positions are unavailable.'
        if diag['recommended_status']=='non_electrical':
            check(not d['blocks'] and not any(v['segments'] or v['vias'] for v in d['routing']['routes'].values())
                and not diag['pcb']['cache_features'] and set(diag['pcb']['pad_types'])<={'np_thru_hole'}
                and d['issues']==['missing schematic export'],'non-electrical review')
            d.update(issues=[],review_status='non-electrical',pattern_path=['board_pattern','non_electrical','artwork'])
            d['board_pattern']='_'.join(d['pattern_path'])
    if d['issues']:
        d['review_status']='partial'
    allocate(d)
    board,pic,offline,hosted=exports(d)
    pdf,png=render(d)
    files={WEB/(short+'.js'):board,WEB/(short+'.sheet.js'):pic,WEB/'loaders'/(row['project_id']+'.html'):hosted,
        folder/'analysis/functional_blocks.yaml':d,pres/'functional_blocks.html':offline,
        pres/'functional_blocks.pdf':pdf,pres/'functional_blocks.png':png,D/'search'/(short+'.json'):list(search_rows(d))}
    files[D/'backlog'/(short+'.json')]=[[p['value'] or p['symbol'],p['footprint'],p['candidate_id'] or '',r]
            for r,p in d['components'].items() if p['physical_bom'] and not p['oomp_id']]
    url=PAGES_URL.rstrip('/')+'/parts/'+d['project_id']+'/functional_blocks.html'
    links=f'[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)'
    status=d['review_status']
    note=d['observations']
    files[folder.parent/'README.md']=marked(folder.parent/'README.md',f"""## Functional blocks

{note}

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

{len(d['blocks'])} blocks · {d['terminal_count']} terminals · {status}

{links}

{d['review_required']}""")
    files[folder.parent/'README_AI.md']=marked(folder.parent/'README_AI.md',f"""## Functional evidence

{links}

Pattern `{d['board_pattern']}` · {status} · {d['membership_method']} · {d['terminal_count']} assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

{d['review_required']}

Planned Pages route after publication · {url}""")
    artifacts={p.relative_to(ROOT).as_posix():put(p,data) for p,data in files.items()}
    state['review']['classification']=status
    event(state,'generated',artifacts=artifacts,bytes=sum(p.stat().st_size for p in files),
        rendered=True,next='verify interactive and electrical evidence')


def index(rows):
    result=[]
    for r in rows:
        f=D/'search'/(r['short']+'.json')
        if f.exists() and current(r).get('rendered') and current(r)['status']!='blocked':
            result.extend(load(f))
    return result


def contact(rows,batch):
    files=[(r,base(r)/'presentation/functional_blocks.png') for r in rows if r['batch']==batch
           and current(r).get('rendered') and current(r)['status']!='blocked']
    if not files:
        return
    columns=2 if len(files)<9 else 3
    sheet=Image.new('RGB',(columns*648,((len(files)+columns-1)//columns)*474),'#daddd8')
    for i,(r,p) in enumerate(files):
        with Image.open(p) as im:
            im.thumbnail((630,458),Image.Resampling.LANCZOS)
            sheet.paste(im,(i%columns*648+9,i//columns*474+8))
    data=io.BytesIO()
    sheet.save(data,'PNG')
    put(D/'contacts'/(batch+'.png'),data.getvalue())


def checkpoint(rows,batch):
    items=index(rows)
    put(WEB/'viewer.js',(TEMPLATE/'viewer.js').read_bytes())
    combined=items+load(D.parent.parent/'block_search.json')
    peers=defaultdict(list)
    for e in combined:
        peers[e['path'].replace('/','_')].append([e['board'],e['block'],e['title']])
    for name,options in peers.items():
        put(WEB/'roles'/(name+'.js'),'peers['+script(name)+']='+script(options)+';')
    for d in pilots():
        if not (WEB/(d['short']+'.js')).exists():
            d['outline']=read(ROOT/'config/part_details'/d['project_id']/'working.yaml')['cad']['outline']
            board,pic,*_=exports(d)
            put(WEB/(d['short']+'.js'),board)
            put(WEB/(d['short']+'.sheet.js'),pic)
    put(D/'search.json',items)
    contact(rows,batch)
    from ..catalog.working import build,missing
    build(items,rows,batch,marked)
    missing(rows)

"""Build self-contained interactive diagrams and Pages-compatible comparison views."""
import base64
from collections import defaultdict
from functools import lru_cache
import json
from pathlib import Path

import pymupdf as pdf

from ..analysis.working import check, source, signatures
from ..common.working import ROOT, REPORT, catalog, save
from ..nested.working import numbers, children
from ..categories.working import category, NAV_URL
from project_config import PROJECT_URL

HERE = Path(__file__).parent
# Extra excerpts only. No new assignments are published in the five-board library.
EXCERPTS = {
    '7b2916': ('CH334F Mini USB Hub', [
        ('clock/crystal/12_mhz', '12 MHz crystal', 'Y1', 'XIN and XOUT on X2')]),
    '7f0f0e': ('AR1100', [
        ('clock/crystal/12_mhz', '12 MHz resonator', 'Y1', 'Three-terminal resonator on OSC1 and OSC2')]),
    '79e111': ('MSA301', [
        ('connector/i2c/stemma_qt','Bus access','CONN3 CONN4 JP1','Two QT ports and JP1'),
        ('level_translation/mosfet/dual_i2c','Level shift','Q2 R3','Dual FET and pull-ups')]),
    'a404ce': ('ADXL343 breakout', [
        ('sensor/motion/accelerometer/adxl343','ADXL343','U1 C1','Sensor and bypass'),
        ('level_translation/mosfet/dual_i2c','Level shift','Q3 R8','2N7002D and pull-ups'),
        ('connector/header/mode','Mode pins','JP1 D1 R5 R6','Shared header and discrete bias resistors')])
}


def group(path):
    family = '/'.join(path.split('/')[:2])
    if path=='communication/handshake/cs_address':
        return path
    if family == 'connector/header':
        return path
    if family.startswith('indicator/'):
        return 'indicator'
    return family


def extras():
    boards = {row['short']:row for row in catalog()}
    for short,(title,examples) in EXCERPTS.items():
        board=boards[short]
        base,cad,signals,pads,parts,_,_=source(board)
        blocks=[]
        for i,(path,label,reftext,note) in enumerate(examples):
            refs=reftext.split()
            pins={r:parts[r]['pins'] for r in refs}
            values=[parts[r]['value'] or parts[r]['symbol'].split(':')[-1] for r in refs]
            nets=sorted({n for ps in pins.values() for p in ps for n in p['pcb_nets']})
            blocks.append(dict(id='E'+str(i+1),primary=refs[0],supporting=refs[1:],label=label,
                category_path=path,description=note,units={},pcb_nets=nets,
                signatures=signatures(refs,parts,pins,values),role_values=values))
        yield dict(short=short,title=title,project_id=board['id'],owner=board['owner'],components=parts,
                   size_mm=[cad['width'],cad['height']],blocks=blocks),base,cad,signals,pads


def outline(cad):
    chains=list(cad['outline'])
    path=list(chains.pop(0))
    while chains:
        for i,chain in enumerate(chains):
            if path[-1] in (chain[0],chain[-1]):
                path.extend((chain if path[-1]==chain[0] else chain[::-1])[1:])
                chains.pop(i)
                break
        else:
            raise ValueError('Expected one connected pilot board outline')
    check(path[0]==path[-1], 'Open outline')
    return path


@lru_cache(maxsize=64)
def excerpt(filename,stamp,positions,window=()):
    # Keep the source arrangement. Both references and original lettering remain in the crop.
    with pdf.open(filename) as doc:
        check(len(doc)==1 and positions,filename)
        xs,ys=zip(*positions)
        cx=(min(xs)+max(xs))/2
        cy=(min(ys)+max(ys))/2
        h=max(52,max(ys)-min(ys)+53,(max(xs)-min(xs)+56)/1.8)
        rect=pdf.Rect(cx-.9*h,cy-h/2,cx+.9*h,cy+h/2)*(72/25.4)
        if window:
            rect=pdf.Rect(window)*(72/25.4)
            for x,y in positions:
                check(window[0]<=x<=window[2] and window[1]<=y<=window[3], (filename,window,x,y))
        clip=rect & doc[0].rect
        pix=doc[0].get_pixmap(clip=clip,matrix=pdf.Matrix(1280/clip.width,1280/clip.width))
        return dict(image=base64.b64encode(pix.tobytes('png')).decode(),
                    bounds=[round(n*25.4/72,3) for n in clip])


def pack(result):
    d,base,cad,signals,pads=result
    off=cad['origin']
    def xy(pos):
        return [round(x-o,4) for x,o in zip(pos,off)]
    tracks=[]
    for net,items in signals.items():
        for f in items:
            if f['kind']=='segment':
                tracks.append([net,*xy(f['start']),*xy(f['end']),f['width'],int('B.Cu' in f['layers'])])
            elif f['kind']=='via':
                tracks.append([net,*xy(f['position']),f['size']])
    contacts=[]
    for ref,items in pads.items():
        for pad in items:
            a,b=pad['size']
            drill=pad.get('drill',{}).get('size',[0])[0]
            radius=min(a,b)*pad.get('roundrect_rratio',0) if pad['shape']=='roundrect' else (
                min(a,b)/2 if pad['shape'] in ('circle','oval') else 0)
            contacts.append([ref,pad['number'],*xy(pad['position']),a,b,-pad['rotation'],radius,drill,pad['net']])
    board=dict(id=d['short'],project=d['project_id'],title=d['title'],owner=d['owner'],size=d['size_mm'],
               note=d.get('observations'),routes=d.get('routing',{}).get('routes',{}),check=d.get('review_required'),edges=d.get('diagram_links',[]),
               outline=outline(cad),holes=[[p['x'],p['y'],p['drill_x']] for p in cad['holes'] if not any(
                    f['reference']==p['reference'] and f.get('drill') for f in pads.get(p['reference'],[]))],
               tracks=tracks,pads=contacts)
    examples=[]
    sheet=base/'mcp_assets/schematic/sheets.pdf'
    for block in d['blocks']:
        refs=[block['primary']]+block['supporting']
        items=[]
        positions=[]
        for r in refs:
            c=d['components'][r]
            units=block['units'].get(r)
            points=[u['at_mm'] for u in c['placements'] if u['page']==1 and (
                not units or str(u['unit']) in [str(ord(n)-64) for n in units])]
            check(points,(d['short'],r))
            positions.extend(map(tuple,points))
            pins=[pin for pin in c['pins'] if not units or pin['unit'] in units]
            items.append(dict(ref=r,value=c['value'] or c['footprint'].split(':')[-1],url=c['part_url'],
                              candidateNote=c.get('candidate_evidence',{}).get('basis'),
                              footprint=c['footprint'].split(':')[-1],oomp_id=c['oomp_id'],candidate=c['candidate_id'],github=c['github_url'],
                              side=c['side'],pos=c['pad_centroid_mm'],schematic=points,units=units,
                              pins=[p['pin']+' '+(p['net'] or 'NC') for p in pins],
                              pads=[pin['pin'] for pin in pins],nets=sorted({n for p in pins for n in p['pcb_nets']})))
        path = block.get('design_path', ['functional_block', *block['category_path'].split('/')])
        if block.get('part_id'):
            path = [*path,block['design_name']]
            check('_'.join(path)==block['part_id'], 'Broken module path')
        examples.append(dict(levels=path,**category(block['category_path']),key=d['short']+'/'+block['id'],id=block['id'],board=d['short'],
             title=block['label'],description=block['description'],group=group(block['category_path']),
             layout=block.get('layout'),source=d.get('source_label'),
             path=block['category_path'],part=block.get('part_id'),sig=block['signatures'],
             items=items,nets=block['pcb_nets'],ports=block.get('ports',{}),children=children(block,d['components']),
             **excerpt(str(sheet),sheet.stat().st_mtime_ns,tuple(positions),tuple(block.get('sheet_window_mm',())))))
    return board,examples


def pages(results):
    from ..examples.working import lookup, canonical
    templates=[(HERE/n).read_text(encoding='utf-8') for n in ('page.html','style.css','app.js')]
    template=templates[0].replace('/*STYLE*/',templates[1]).replace('/*APP*/',templates[2])
    aliases=numbers(results)
    boards={}
    groups=defaultdict(list)
    blocks=[]
    for result in [*results,*extras()]:
        board,examples=pack(result)
        boards[board['id']]=board
        for b in examples:
            if b['part']:
                b['address']=lookup()[b['part']]
                b['family']=list(canonical(b['levels']))
            b['alias']=f"{aliases[b['part']]} / {b['layout']}" if b['part'] else None
            blocks.append(b)
            groups[b['group']].append(b)
    check(all(len({e['board'] for e in g})>1 for g in groups.values()),'No comparison')
    from ..common.working import LIB, read
    tree={}
    for pid in read(LIB/'index.yaml')['parts']:
        record=read(LIB/pid/'working.yaml')
        chosen=record.get('representative')
        if not chosen:continue
        from ..navigation.working import title
        tree[pid]=dict(category=record.get('category'),color=record.get('color'),name=title(record),parent=record['parent_id'],kind=record['kind'],
                       example=chosen['example'],count=record['board_count'],ideal=record.get('ideal'))
    def generate(default,items,standalone):
        keys={b['board'] for b in items}
        payload=dict(navigation=NAV_URL,projectURL=PROJECT_URL.rstrip('/'),start=default,full=standalone,tree=tree if standalone else {},boards={k:v for k,v in boards.items() if k in keys},blocks=items)
        serialized=json.dumps(payload,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
        return template.replace('/*DATA*/',serialized).encode()
    yield REPORT/'index.html',generate(results[0][0]['short'],blocks,True)
    for d,base,*_ in results:
        yield base/'presentation/functional_blocks.html',generate(d['short'],blocks,True)
    emitted=set()
    for b in blocks:
        if b['part'] and b['part'] not in emitted:
            emitted.add(b['part'])
            from ..examples.working import folder as example_folder
            yield example_folder(b['part'])/'index.html',generate(b['key'],groups[b['group']],False)


def publish(results,write=True):
    count=0
    for p,html in pages(results):
        if write:
            save(p,html)
        else:
            check(p.exists() and p.read_bytes()==html, 'Regenerate '+str(p.relative_to(ROOT)))
        count+=1
    print(f'{count} interactive pages {"built" if write else "verified"}.')


if __name__=='__main__':
    from ..working import load
    from ..library.working import build
    results=load()
    build(results,write=False)
    publish(results)

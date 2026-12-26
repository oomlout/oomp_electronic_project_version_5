"""Variable diagram sheets. Keep board geometry and net names alongside every group."""
import pymupdf as fitz
from .vector.working import Sheet
from math import ceil
from ...categories.working import levels
from ...analysis.working import check


def rgb(s):
    return tuple(int(s[i:i+2],16)/255 for i in (1,3,5))


INK=rgb('#172f37')
MUTE=rgb('#45606a')
PAPER=rgb('#f6f6ef')


def text(page,x,y,value,size=10,color=INK,maxw=500,bold=False):
    font='hebo' if bold else 'helv'
    value=str(value).replace('Ω','Ohm').replace('Ω','Ohm').replace('μ','µ').encode('latin1','replace').decode('latin1')
    measure=page.fonts[font].text_length
    if measure(value,size)>maxw:
        low,high=0,len(value)
        while high-low>1:
            mid=(low+high)//2
            if measure(value[:mid]+'...',size)<=maxw:
                low=mid
            else:
                high=mid
        value=value[:low]+'...'
    if value:
        page.insert_text((x,y),value,fontname=font,fontsize=size,color=color)


def trail(page,x,y,path,width):
    size=min(8.5,width/((len('_'.join(path))+.1)*.6))
    check(size>=4,'long ID in diagram')
    for i,(name,url) in enumerate(levels(path)):
        value=('_' if i else '')+name
        w=len(value)*size*.6
        page.insert_text((x,y),value,fontname='cour',fontsize=size,color=INK)
        page.insert_link(dict(kind=fitz.LINK_URI,uri=url,**{'from':fitz.Rect(x,y-size,x+w,y+2)}))
        x+=w


def plot(page,d,bounds,active=None):
    x,y,w,h=bounds
    chains=d['outline']
    pads=[(p,b) for b in d['blocks'] for r in [b['primary'],*b['supporting']]
          for p in d['components'][r]['pads'] if any(pin['pin']==p['number'] and pin['leaf'].split('/')[0]==b['id']
              for pin in d['components'][r]['pins'])]
    pts=[p for line in chains for p in line]+[p['xy_mm'] for p,b in pads]
    if not pts:
        text(page,x+10,y+h/2,'No mapped pad geometry',10,MUTE,w-12)
        return
    a,c=[min(p[i] for p in pts) for i in (0,1)]
    W,H=[max(p[i] for p in pts)-z for i,z in enumerate((a,c))]
    scale=min((w-12)/max(W,5),(h-12)/max(H,5))
    def point(p):
        return (x+w*.5+(p[0]-a-W*.5)*scale,y+h*.5+(p[1]-c-H*.5)*scale)
    for line in chains:
        if len(line)>1:
            page.draw_polyline([point(p) for p in line],color=MUTE,width=.75)
    for hole in d.get('holes',[]):
        pt=point([hole['x'],hole['y']])
        rad=scale*min(hole['drill_x'],hole['drill_y'])/2
        page.draw_circle(pt,rad,color=None,fill=MUTE)
        page.draw_circle(pt,max(.15,rad-.7),color=None,fill=PAPER)
    groups={}
    for p,b in pads:
        color=rgb(b['color']) if not active or active==b['id'] else (.79,.83,.83)
        groups.setdefault(color,[]).append(p)
    for color,items in groups.items():
        for p in items:
            page.draw_circle(point(p['xy_mm']),min(4,max(.65,min(p['size_mm'])*scale*.43)),color=None,fill=color)


def render(d):
    pdf=fitz.open()
    blocks=d['blocks']
    count=max(1,ceil(len(blocks)/6))
    for i in range(count):
        page=Sheet(pdf.new_page(width=842,height=595))
        page.draw_rect(page.rect,fill=PAPER,color=None)
        text(page,25,30,f"OOMP   /   {d['short']}   /   {len(blocks)} BLOCKS   /   {d['terminal_count']} TERMINALS   /   {d['review_status'].upper()}",10,MUTE,bold=True)
        text(page,765,30,f'{i+1} / {count}',10,MUTE)
        text(page,25,62,d['title'],23,INK,790,True)
        trail(page,25,82,d['pattern_path'],780)
        plot(page,d,(20,101,274,302))
        text(page,25,417,'Front view  /  pad centres',11,MUTE)
        size=d['size_mm']
        text(page,25,436,('%g x %g mm'%tuple(size) if all(size) else 'Outline unavailable'),10)
        local=blocks[i*6:i*6+6]
        shared={n for b in local for n in b['ports']}
        signals=sorted(shared,key=lambda n:(n.upper() in ('GND','VCC','3.3V'),-sum(n in b['ports'] for b in local),n))[:6]
        text(page,25,459,'SHARED NETS' if signals else 'EVIDENCE',9,MUTE,bold=True)
        for col,b in enumerate(local):
            if signals:
                text(page,132+26*col,459,b['id'],8,rgb(b['color']),25,True)
        for j,n in enumerate(signals):
            y=473+j*14
            text(page,25,y,n,8.5,INK,101)
            page.draw_line((129,y-3),(281,y-3),color=(.81,.84,.82),width=.5)
            for col,b in enumerate(local):
                if n in b['ports']:
                    page.draw_circle((138+26*col,y-3),3.5,color=None,fill=rgb(b['color']))
        note=d['observations']
        if not signals:
            page.insert_textbox((25,473,287,555),str(note)[:170],fontname='helv',fontsize=9.5,color=INK)
        for j,b in enumerate(blocks[i*6:i*6+6]):
            y=100+j*76
            color=rgb(b['color'])
            page.draw_rect((301,y,818,y+70),fill=(1,1,1),color=None)
            page.draw_rect((301,y,306,y+70),fill=color,color=None)
            text(page,317,y+17,b['id']+'   '+b['label'],12,color,216,True)
            text(page,542,y+17,'  '.join([b['primary'],*b['supporting']]),10,INK,264)
            trail(page,317,y+32,b['design_path'],488)
            text(page,317,y+47,b['description'],9.5,INK,480)
            ports=['%s > %s'%(n,','.join(v)) for n,v in b['ports'].items()]
            text(page,317,y+61,'    '.join(ports) or ('No shared schematic net' if d['evidence']['schematic_sha256'] else 'No shared PCB net'),8.5,MUTE,482)
        if not blocks:
            text(page,320,144,'No supported electrical blocks',18)
        footer=' · '.join(d['issues']) if d['issues'] else d['review_required'] if not blocks else str(note)
        text(page,25,576,'Design evidence only   /   '+footer,9,MUTE,790)
        page.finish()
    data=pdf.tobytes(garbage=4,deflate=True,no_new_id=True)
    pdf.close()
    with fitz.open(stream=data,filetype='pdf') as checkpdf:
        for i,page in enumerate(checkpdf):
            check(len(page.get_links())==len(d['pattern_path'])+sum(len(b['design_path']) for b in blocks[i*6:i*6+6]),'diagram links')
            for word in page.get_text('words'):
                check(page.rect.contains(fitz.Rect(word[:4])),'text outside page')
        return data,checkpdf[0].get_pixmap(matrix=fitz.Matrix(1.5,1.5)).tobytes('png')

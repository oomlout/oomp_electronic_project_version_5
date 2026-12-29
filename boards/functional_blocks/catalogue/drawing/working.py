"""Variable diagram sheets. Keep board geometry and net names alongside every group."""
import pymupdf as fitz
from .vector.working import Sheet
from math import ceil
from ...categories.working import levels
from ...analysis.working import check


def concise_issues(d):
    summaries={
        'c3db2e':'Binary Eagle. Schematic and PCB disagree. Verify the battery contacts, JP1 and JP2, and display supply.',
        '31474c':"Binary Eagle. Schematic and PCB disagree. Verify the battery contacts and regulator sites IC2 and IC2'0.",
        '1a3356':'Eight parallel capacitors lack unique reference mappings. Check the annotated schematic before reusing the layout.'}
    return summaries.get(d['short'],'Review the unresolved CAD evidence before reuse.')+f" See all {len(d['issues'])} diagnostics in the analysis."


def rgb(s):
    return tuple(int(s[i:i+2],16)/255 for i in (1,3,5))


INK=rgb('#172f37')
MUTE=rgb('#45606a')
PAPER=rgb('#f6f6ef')


def printable(value):
    value=str(value).translate(str.maketrans({ord(c):'-' for c in '\u2212\u2010\u2011\u2012\u2013\u2014'}))
    value=value.replace('\u2192','->').replace('\u2190','<-').replace('\u2264','<=').replace('\u2265','>=')
    # Helvetica in the printable PDF has no Unicode subscripts (e.g. CO2).
    value=value.translate({0x2080+i:str(i) for i in range(10)})
    return value.replace('\u03a9','Ohm').replace('\u2126','Ohm').replace('\u03bc','\xb5').encode('cp1252','replace').decode('cp1252')


def text(page,x,y,value,size=10,color=INK,maxw=500,bold=False):
    font='hebo' if bold else 'helv'
    value=printable(value)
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


def trail(page,x,y,path,width,*,public=False):
    if public:
        from ...categories.working import PROJECT_URL
        from ...examples.working import canonical,lookup
        address=lookup()['_'.join(path)]
        family,example,number=address.split('/')
        branch=canonical(path)
        check('_'.join(branch)==family,'example family drift')
        url=PROJECT_URL.rstrip('/')+'/tree/main/parts/'+family+'/example'
        items=[*levels(branch),(example,url),(number.removeprefix('example_'),url+'/'+number)]
        # Navigation uses canonical levels. The historical usb/hub spelling
        # maps to one usb_hub link while retaining its public example ID.
        check(len(items)==len(branch)+2 and
              '_'.join(name for name,_ in items)==family+'_'+number and
              items[-1][1].endswith('/parts/'+address) and
              len(set(uri for _,uri in items))==len(items),'example links')
    else:
        items=list(levels(path))
    size=min(8.5,width/((len('_'.join(name for name,url in items))+.1)*.6))
    check(size>=4,'long ID in diagram')
    for i,(name,url) in enumerate(items):
        value=('_' if i else '')+name
        w=len(value)*size*.6
        page.insert_text((x,y),value,fontname='cour',fontsize=size,color=INK)
        page.insert_link(dict(kind=fitz.LINK_URI,uri=url,**{'from':fitz.Rect(x,y-size,x+w,y+2)}))
        x+=w
    return [uri for _,uri in items]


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
    from collections import Counter
    pdf=fitz.open()
    destinations=[]
    blocks=d['blocks']
    count=max(1,ceil(len(blocks)/6))
    for i in range(count):
        page=Sheet(pdf.new_page(width=842,height=595))
        page.draw_rect(page.rect,fill=PAPER,color=None)
        text(page,25,30,f"OOMP   /   {d['short']}   /   {len(blocks)} BLOCKS   /   {d['terminal_count']} TERMINALS   /   {d['review_status'].upper()}",10,MUTE,bold=True)
        text(page,765,30,f'{i+1} / {count}',10,MUTE)
        title_width=page.fonts['hebo'].text_length(printable(d['title']),1)
        text(page,25,62,d['title'],min(23,max(14,789.8/max(1,title_width))),INK,790,True)
        destinations.append(trail(page,25,82,d['pattern_path'],780))
        check(len(destinations[-1])==len(d['pattern_path']),'pattern levels')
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
            width=page.fonts['helv'].text_length(n,1)
            fontsize=min(8.5,100/max(width,1))
            signal=n
            if fontsize<6.5:
                # Preserve Rx/Tx, pin numbers and other distinguishing suffixes.
                signal=n[:9]+'...'+n[-10:]
                fontsize=min(8.5,100/page.fonts['helv'].text_length(signal,1))
            text(page,25,y,signal,fontsize,INK,101)
            page.draw_line((129,y-3),(281,y-3),color=(.81,.84,.82),width=.5)
            for col,b in enumerate(local):
                if n in b['ports']:
                    page.draw_circle((138+26*col,y-3),3.5,color=None,fill=rgb(b['color']))
        note=d['observations']
        if not signals:
            page.insert_textbox((25,473,287,555),printable(note)[:170],fontname='helv',fontsize=9.5,color=INK)
        for j,b in enumerate(blocks[i*6:i*6+6]):
            y=100+j*76
            color=rgb(b['color'])
            page.draw_rect((301,y,818,y+70),fill=(1,1,1),color=None)
            page.draw_rect((301,y,306,y+70),fill=color,color=None)
            heading=b['id']+'   '+b['label']
            extent=page.fonts['hebo'].text_length(printable(heading),1)
            pts=min(12,max(9,215.8/max(1,extent)))
            text(page,317,y+17,heading,pts,color,216,True)
            text(page,542,y+17,'  '.join([b['primary'],*b['supporting']]),10,INK,264)
            destinations[-1].extend(trail(page,317,y+32,b['design_path'],488,public=d.get('preserve_roles',False)))
            description=printable(b['description'])
            extent=page.fonts['helv'].text_length(description,1)
            pts=min(9.5,max(7.5,479.8/max(1,extent)))
            text(page,317,y+47,description,pts,INK,480)
            ports=['%s > %s'%(n,','.join(v)) for n,v in b['ports'].items()]
            text(page,317,y+61,'    '.join(ports) or ('No shared schematic net' if d['evidence']['schematic_sha256'] else 'No shared PCB net'),8.5,MUTE,482)
        if not blocks:
            text(page,320,144,'No supported electrical blocks',18)
        footer=' · '.join(d['issues']) if d['issues'] else d['review_required'] if not blocks else str(note)
        if d['short']=='92bf95' and any('Export merges D7 and D8' in i for i in d['issues']):
            footer='Binary Eagle source. Export joins D7 and D8. Converted copper separates them. See analysis for JP4.8, U$1.D7 and N$101.'
        if d['evidence'].get('source_overlay') and not note.startswith(('Original Eagle','J10 DTR')):
            warning='Source overlay. Eagle schematic and PCB agree. Converted sheet differs.'
            footer=warning+'   /   '+(' · '.join(d['issues']) if d['issues'] else note.split('Original Eagle')[0])
        if d['short']=='b77209' and not d['issues']:
            footer='SJ1-4 copper overlaps the centre and GND lands. Continuity and cuts unverified. Keep schematic assignments separate.'
        if d['issues'] and d['evidence'].get('source_overlay'):
            text(page,25,571,'Design evidence only   /   Source overlay. Eagle schematic and PCB agree. Converted sheet differs.',9,MUTE,790)
            text(page,25,584,' · '.join(d['issues']),9,INK,790)
        else:
            if d['issues'] and page.fonts['helv'].text_length(printable(footer),9)>1410:
                footer=concise_issues(d)
            message='Design evidence only   /   '+footer
            if page.fonts['helv'].text_length(printable(message),9)>790:
                words=message.split()
                line=words.pop(0)
                while words and page.fonts['helv'].text_length(printable(line+' '+words[0]),9)<=790:
                    line+=' '+words.pop(0)
                text(page,25,571,line,9,MUTE,790)
                text(page,25,584,' '.join(words),9,MUTE,790)
            else:
                text(page,25,576,message,9,MUTE,790)
        page.finish()
    data=pdf.tobytes(garbage=4,deflate=True,no_new_id=True)
    pdf.close()
    with fitz.open(stream=data,filetype='pdf') as checkpdf:
        for i,page in enumerate(checkpdf):
            check(Counter(link.get('uri') for link in page.get_links())==Counter(destinations[i]),'diagram links')
            for word in page.get_text('words'):
                check(page.rect.contains(fitz.Rect(word[:4])),'text outside page')
        return data,checkpdf[0].get_pixmap(matrix=fitz.Matrix(1.5,1.5)).tobytes('png')

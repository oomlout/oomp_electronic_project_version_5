"""A4 diagrams in points. All board geometry is front-view millimetres."""
import math
from html import escape
from ..categories.working import CATEGORIES, levels
from pathlib import Path
import pymupdf as pdf
from boards.presentation.sheet.working import text, line, INK, DIM, ACCENT, WHITE, PALE, LIGHT
from ..common.working import save, REPORT

BLUE=(.16,.32,.54)
GOLD=(.68,.30,.075)
GRAY=(.80,.83,.84)
FAINT=(.90,.92,.92)
POINT=72/25.4


def box(p,x,y,w,h,fill=WHITE,border=None,stroke=.7):
    p.draw_rect((x,y,x+w,y+h),color=border,fill=fill,width=stroke)


def rule(p,y):
    line(p,32,y,810,y,PALE,.8)


def page(doc, title, sub, tag, footer):
    p=doc.new_page(width=842,height=595)
    box(p,17,17,808,561,WHITE,INK,1.1)
    text(p,32,43,sub.upper(),10,ACCENT,'hebo',540)
    text(p,32,72,title,23,INK,'hebo',590)
    text(p,809,48,'OOMP',16,INK,'hebo',align='right')
    text(p,809,70,tag,11,DIM,'cour',205,'right')
    rule(p,86)
    rule(p,543)
    text(p,32,563,footer,9,DIM,'helv',770)
    return p


def color(b):
    return tuple(channel/255 for channel in bytes.fromhex(b['color'][1:]))


def uri(p,rect,url):
    p.insert_link(dict(kind=pdf.LINK_URI, **{'from':pdf.Rect(rect)}, uri=url))


def identity(p,b,x,y,width):
    path=[*b['design_path'],b['design_name']]
    size=min(10,width/(len(b['part_id'])*.6))
    p.insert_text((x,y),b['part_id'],fontname='cour',fontsize=size,color=color(b))
    for i,(label,url) in enumerate(levels(path)):
        end=x+size*.6*(len(label)+int(i>0))
        uri(p,(x,y-size,end,y+size*.32),url)
        x=end



def refs(b):
    return [b['primary']]+b['supporting']


def write_doc(doc,path,images=True):
    save(path.with_suffix('.pdf'),doc.tobytes(garbage=4,deflate=True,no_new_id=True))
    if images:
        p=doc[0]
        save(path.with_suffix('.png'),p.get_pixmap(matrix=pdf.Matrix(2,2)).tobytes())
        svg=p.get_svg_image(text_as_path=False)
        overlays=[]
        for item in p.get_links():
            r=item['from']
            url=escape(item['uri'])
            overlays.append(f'<a href="{url}" target="_blank"><title>{url.split("/")[-1]}</title>'
                            f'<rect x="{r.x0}" y="{r.y0}" width="{r.width}" height="{r.height}" fill="transparent"/></a>')
        save(path.with_suffix('.svg'),svg.replace('</svg>', ''.join(overlays)+'</svg>'))


def board_map(p,result,area,b=None,scale=None,labels=False):
    data,base,cad,signals,pads=result
    ix,iy=cad['origin']
    x,y,w,h=area
    if scale is None:
        reserve=100 if labels and b and b.get('sheet_window_mm') else 6
        scale=min((w-reserve)/cad['width'],(h-6)/cad['height'])
    x+=(w-scale*cad['width'])/2
    y+=(h-scale*cad['height'])/2
    def pt(pos):
        return (x+(pos[0]-ix)*scale,y+(pos[1]-iy)*scale)
    def local(pos):
        return (x+pos[0]*scale,y+pos[1]*scale)
    cmap={(r,pin['pin']):color(n) for n in data['blocks'] for r in refs(n)
          for pin in data['components'][r]['pins']
          if r not in n['units'] or pin['unit'] in n['units'][r]}
    for chain in cad['outline']:
        p.draw_polyline([local(v) for v in chain],color=INK,width=.85)
    for hole in cad['holes']:
        p.draw_circle(local((hole['x'],hole['y'])),max(.45,scale*(hole['drill_x'] or .2)/2),color=DIM,width=.5)
    active=set(b['pcb_nets'])-{'GND','SHLD',''} if b else set()
    for net,features in sorted(signals.items(),key=lambda t:t[0] in active):
        for f in features:
            front='F.Cu' in f.get('layers',[])
            c=(ACCENT if front else GOLD) if net in active else FAINT
            if f['kind']=='segment':
                p.draw_line(pt(f['start']),pt(f['end']),color=c,width=max(.28,scale*f['width']*.75),lineCap=1)
            if f['kind']=='via':
                p.draw_circle(pt(f['position']),max(.32,scale*f['size']/2),color=c,width=.4,fill=WHITE)
    for r,items in pads.items():
        for f in items:
            c=cmap.get((r,f['number']),GRAY)
            if b:
                c=color(b) if r in refs(b) and (r not in b['units'] or any(
                    p['pin']==f['number'] and p['unit'] in b['units'][r] for p in data['components'][r]['pins'])) else GRAY
            a,d=[v*scale for v in f['size']]
            u,v=pt(f['position'])
            if round(f['rotation']/90)%2:
                a,d=d,a
            if f['shape'] in ('circle','oval'):
                p.draw_oval((u-a/2,v-d/2,u+a/2,v+d/2),fill=c,color=None)
            else:
                box(p,u-a/2,v-d/2,a,d,c)
    if labels and b and b.get('sheet_window_mm'):
        # Keep labels outside the board and sort leaders by terminal height on each side.
        left,top,width,height=area
        for side in (0,1):
            selected=[]
            for ref in refs(b):
                u,v=local(data['components'][ref]['pad_centroid_mm'])
                if int(u>=left+width/2)==side:
                    selected.append((v,u,ref))
            last=top-10
            for i,(v,u,ref) in enumerate(sorted(selected)):
                ly=min(top+height-8-15*(len(selected)-i-1),max(last+15,top+8,v))
                last=ly
                tw=pdf.get_text_length(ref,fontname='hebo',fontsize=9)+8
                edge=left+width-tw if side else left+tw
                start=edge if side else left
                line(p,u,v,edge,ly,color(b),.6)
                box(p,start,ly-6,tw,12,WHITE,color(b),.6)
                text(p,start+tw/2,ly+3,ref,9,INK,'hebo',align='center')
    elif labels and b:
        taken=[]
        for r in refs(b):
            u,v=local(data['components'][r]['pad_centroid_mm'])
            width=pdf.get_text_length(r,fontname='hebo',fontsize=9)+6
            for dy in [0,14,-14,28,-28,42,-42,56,-56]:
                rect=pdf.Rect(u-width/2,v-6+dy,u+width/2,v+6+dy)
                if not any(rect.intersects(old) for old in taken):
                    break
            taken.append(rect)
            if dy:
                line(p,u,v,u,v+dy,INK,.6)
            p.draw_rect(rect,fill=WHITE,color=INK,width=.45)
            text(p,u,v+3+dy,r,9,INK,'hebo',align='center')


def overview(result):
    d,base,*_=result
    doc=pdf.open()
    p=page(doc,d['title'],d['owner']+'    /    Functional blocks',d['short']+'   FB 01',
           '')
    nodes=d['blocks']
    cols=4 if len(nodes)==8 else 3
    gap=62
    width=(778-gap*(cols-1))/cols
    rects={}
    for i,b in enumerate(nodes):
        x=32+(i%cols)*(width+gap)
        y=[151,284][i//cols] if i<2*cols else 97
        if i==6 and cols==3:
            x=32+width+gap
        if len(nodes)!=7:
            y-=23
        height=84 if i<cols*2 else 26
        rects[b['id']]=(x,y,width,height)
        c=color(b)
        box(p,x,y,width,height,WHITE,c,1)
        box(p,x,y,4,height,c)
        uri(p,(x,y,x+width,y+height),list(levels([*b['design_path'],b['design_name']]))[-1][1])
        if height>=40:
            text(p,x+width-10,y+17,b['category'].upper(),8.5,c,'hebo',align='right')
        text(p,x+12,y+17,b['id'],10,c,'hebo')
        if height<40:
            text(p,x+37,y+17,b['label']+'    '+ ' '.join(refs(b)),10,INK,'hebo',width-44)
            continue
        text(p,x+12,y+38,b['label'],15,INK,'hebo',width-19)
        text(p,x+12,y+55,b['description'],9.8,DIM,'helv',width-19)
        rs=' '.join(refs(b))
        if len(rs)>23:
            rs=rs[:rs.rfind(' ',0,17)]+' +'+str(len(refs(b))-len(rs[:rs.rfind(' ',0,17)].split()))
        text(p,x+12,y+73,rs,10,c,'cour',width-19)
    for e in d['diagram_links']:
        a,b=[rects[t] for t in e['nodes']]
        c=GOLD if e['label'] in ('VCC','5 V','3.3 V') else INK
        if a[1]==b[1]:
            y=a[1]+a[3]/2
            x=a[0]+a[2]
            line(p,x,y,b[0],y,c,1.3)
            text(p,(x+b[0])/2,y-6,e['label'],10,c,'hebo',gap-3,'center')
        else:
            a,b=sorted([a,b],key=lambda t:t[1])
            x=a[0]+a[2]/2
            y=a[1]+a[3]
            line(p,x,y,x,b[1],c,1.3)
            text(p,x+7,(y+b[1])/2+3,e['label'],10,c,'hebo')
    rule(p,388)
    board_map(p,result,(37,404,202,123))
    text(p,243,404,'OOMP BLOCK ID',9,INK,'hebo')
    text(p,810,404,'Select any level to browse its variants on GitHub',9,DIM,'helv',align='right')
    for i,b in enumerate(nodes):
        y=420+i*16
        text(p,243,y,b['id'],9,color(b),'hebo')
        text(p,264,y,b['category'].capitalize(),9,color(b),'hebo')
        identity(p,b,311,y,499)
    for y,heading,note in [(556,'Circuit',d['observations']),(570,'Check',d['review_required'])]:
        text(p,32,y,heading,9.5,INK,'hebo')
        text(p,77,y,note,9.5,DIM,'helv',731)
    write_doc(doc,base/'presentation/functional_blocks')
    return doc


def crop(p,source,d,b,area,zoom=None):
    # Sheet coordinates in the stored KiCad PDF are mm converted to points.
    positions=[u['at_mm'] for r in refs(b) for u in d['components'][r]['placements']
               if u['page']==1 and (r not in b['units'] or str(u['unit']) in
                [str(ord(unit)-64) for unit in b['units'][r]] or r==b['primary'])]
    if not positions:
        raise ValueError(b['id'])
    x,y,w,h=area
    xs,ys=zip(*positions)
    cx=(max(xs)+min(xs))/2*POINT
    cy=(max(ys)+min(ys))/2*POINT
    margin=68 if b['label']=='ADXL343' else 46
    z=zoom or min(w/((max(xs)-min(xs)+50)*POINT),h/((max(ys)-min(ys)+margin)*POINT))
    clip=pdf.Rect(cx-w/2/z,cy-h/2/z,cx+w/2/z,cy+h/2/z)
    if b.get('sheet_window_mm'):
        clip=pdf.Rect(b['sheet_window_mm'])*POINT
        z=min(w/clip.width,h/clip.height)
        x+=(w-clip.width*z)/2
        y+=(h-clip.height*z)/2
    cr=clip & source[0].rect
    dest=pdf.Rect(x+(cr.x0-clip.x0)*z,y+(cr.y0-clip.y0)*z,x+(cr.x1-clip.x0)*z,y+(cr.y1-clip.y0)*z)
    p.show_pdf_page(dest,source,0,clip=cr)
    box_outline=pdf.Rect(area[0],area[1],area[0]+w,area[1]+h)
    p.draw_rect(box_outline,color=PALE,width=.75)


def detail(result,sch):
    d,base,*_=result
    doc=pdf.open()
    for b in d['blocks']:
        p=page(doc,b['label'],d['title']+'    /    '+b['id'],d['short']+'   '+b['id'],
          '')
        text(p,32,563,b['category'].upper(),10,color(b),'hebo')
        identity(p,b,107,563,700)
        text(p,32,109,'SCHEMATIC DETAIL',10,ACCENT,'hebo')
        text(p,439,109,'PCB PLACEMENT',10,ACCENT,'hebo')
        text(p,808,109,'%g x %g mm'%tuple(d['size_mm']),10,DIM,'cour',align='right')
        crop(p,sch,d,b,(32,122,385,246))
        board_map(p,result,(446,129,350,218),b,labels=True)
        for x,col,label in [(450,color(b),'Block pads'),(562,ACCENT,'Front tracks'),(689,GOLD,'Back tracks')]:
            box(p,x,359,12,5,col)
            text(p,x+17,365,label,9,DIM)
        rule(p,385)
        text(p,32,406,b['description'],13,INK,'hebo')
        text(p,810,406,b['category_path'].replace('/','  /  '),10,DIM,'cour',445,'right')
        for i,r in enumerate(refs(b)):
            x=32+154*(i%5)
            y=429+39*(i//5)
            component=d['components'][r]
            text(p,x,y,r+('  (candidate)' if component['candidate_id'] else ''),10,ACCENT,'hebo')
            if component['part_url']:
                uri(p,(x,y-11,x+148,y+17),component['part_url'])
            text(p,x,y+14,d['components'][r]['value'] or d['components'][r]['footprint'].split(':')[-1],9.4,INK,'cour',148)
        ports=[n for n in b['ports'] if n!='GND']
        text(p,32,507,'SHARED NETS',9,ACCENT,'hebo')
        text(p,122,507,'   '.join(ports) or 'Ground only',9.5,INK,'cour',679)
        text(p,32,529,'REVIEW',9,GOLD,'hebo')
        text(p,122,529,d['review_required'],9.5,INK,'helv',682)
    write_doc(doc,base/'presentation/functional_block_details',False)
    return doc


PAIRS=[
    ('Serial Basic supplies',0,1,3,
     'Both circuits use a 5 V input, enable tied high and 1 uF on each rail. The two capacitor positions change around U1.'),
    ('XBee Explorer supplies',2,3,4,
     'Both use a MIC5219 with 10 uF and 100 nF on the output. The small capacitor changes sides relative to U3.'),
    ('XBee USB filters',2,3,1,
     'Both use 27 ohm series resistors and 47 pF shunts. R5 pads 1 and 2 swap roles between the two designs.'),
    ('AP2112K capacitor choices',0,4,3,
     'The local pin pattern repeats. The Serial Basic uses 1 uF capacitors and the STEMMA QT board uses 10 uF.'),
    ('BME680 sensor rails',5,6,(2,1),
     'Adafruit regulates VCC and translates the bus. SparkFun shares its 3.3 V rail directly with both sockets and the sensor.'),
    ('BMP384 chip select',7,8,1,
     'U1 pin 6 reaches J3 on the standard board. The Micro ties it to VDD. These are separate circuit designs.'),
    ('BMP384 pull-ups',7,8,3,
     'The same 2.2 kOhm branches use different footprints. Check the solder bridges before assuming the pull-ups are active.'),
    ('BME680 and BME280 bus bias',6,9,3,
     'Both designs use 4.7 kOhm resistors and a three-pad bridge. Inspect the original board for the fitted jumper state.'),
]


def comparison(results):
    doc=pdf.open()
    for j,(title,left,right,i,note) in enumerate(PAIRS):
        pair=[results[left],results[right]]
        indices=i if isinstance(i,tuple) else (i,i)
        sig=[r[0]['blocks'][n]['signatures'] for r,n in zip(pair,indices)]
        match='Same role values' if sig[0]['selection']==sig[1]['selection'] else 'Different values'
        if sig[0]['circuit']!=sig[1]['circuit'] and sig[0]['resistor_symmetric']==sig[1]['resistor_symmetric']:
            match+=' with reversed resistor terminals'
        p=page(doc,title,'OOMP    /    Related circuits',f'PAIR   0{j+1}',
               '')
        scale=min(min(340/r[2]['width'],185/r[2]['height']) for r in pair)
        line(p,421,98,421,473,PALE)
        for index,result in enumerate(pair):
            x=32+index*401
            d,base,cad,*_=result
            b=d['blocks'][indices[index]]
            text(p,32,556+index*14,d['short'],9,color(b),'hebo')
            identity(p,b,85,556+index*14,724)
            text(p,x,113,d['title'],15,INK,'hebo',283)
            text(p,x+377,112,d['short'],10,DIM,'cour',align='right')
            text(p,x,133,'   '.join(r+'  '+d['components'][r]['value'] for r in refs(b)),10,ACCENT,'cour',376)
            board_map(p,result,(x,146,377,192),b,scale,True)
            with pdf.open(base/'mcp_assets/schematic/sheets.pdf') as sch:
                crop(p,sch,d,b,(x,350,377,121))
        geometry='Same relative pad geometry' if sig[0]['placement']==sig[1]['placement'] else 'Different placements'
        text(p,32,494,match+'    /    '+geometry,12,ACCENT,'hebo')
        text(p,807,494,f'PCB scale {scale*25.4/72:.2f} : 1',10,DIM,'cour',align='right')
        text(p,32,520,note,11,INK,'helv',774)
    write_doc(doc,REPORT/'comparisons')
    return doc


def contact(docs,path,headings,scale=1.1):
    pages=[(doc,i) for doc in docs for i in range(len(doc))]
    height=78+((len(pages)+1)//2)*605
    out=pdf.open()
    p=out.new_page(width=1712,height=height)
    # Define fonts in the page resource dictionary before importing nested forms.
    for font in ('helv','hebo','cour'):
        p.insert_font(fontname=font)
    box(p,0,0,1712,height,LIGHT)
    text(p,31,47,headings,27,INK,'hebo')
    text(p,1681,47,'OOMP   /   '+str(len(pages))+' SHEETS',17,ACCENT,'hebo',align='right')
    for i,(doc,num) in enumerate(pages):
        x=10+850*(i%2)
        y=66+605*(i//2)
        p.show_pdf_page(pdf.Rect(x,y,x+842,y+595),doc,num)
        for item in doc[num].get_links():
            uri(p,item['from']+pdf.Rect(x,y,x,y),item['uri'])
    if path.stem in ('boards','wave_a'):
        x,y=877,1308
        text(p,x,y+20,'What changes across these boards',22,INK,'hebo')
        for i,(title,_,_,_,note) in enumerate(PAIRS[:4] if path.stem=='boards' else PAIRS[4:]):
            yy=y+66+i*90
            text(p,x,yy,f'0{i+1}',14,ACCENT,'cour')
            text(p,x+40,yy,title,15,INK,'hebo')
            p.insert_textbox((x+40,yy+10,x+736,yy+66),note,fontsize=13,color=DIM)
        line(p,x,y+420,x+748,y+420,PALE)
        for i,(label,role) in enumerate(CATEGORIES.items()):
            box(p,x+i*150,y+455,15,12,color(role))
            text(p,x+23+i*150,y+466,label.capitalize(),13,INK,'hebo')
        text(p,x,y+505,'Lines show selected shared nets. Track colours indicate the copper side.',13,DIM)
    save(path,p.get_pixmap(matrix=pdf.Matrix(scale,scale)).tobytes())
    save(path.with_suffix('.pdf'),out.tobytes(garbage=4,deflate=True,no_new_id=True))


def render(results):
    pages=[]
    for result in results:
        d,base,*_=result
        pages.append(overview(result))
        with pdf.open(base/'mcp_assets/schematic/sheets.pdf') as sch:
            details=detail(result,sch)
            contact([details],REPORT/(d['short']+'.png'),d['title']+'    /    Block details',.85)
    comp=comparison(results)
    contact([comp],REPORT/'pairs.png','Related circuits    /    Layout comparison')
    contact(pages[5:],REPORT/'wave_a.png','Wave A    /    Sensor breakouts')
    contact(pages[:5],REPORT/'boards.png','Functional blocks    /    Five pilot boards')

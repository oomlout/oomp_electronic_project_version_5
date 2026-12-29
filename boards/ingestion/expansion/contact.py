"""Contact sheet of actual pilot outputs. Missing graphics are explicitly marked."""
from pathlib import Path
import json
import pymupdf
from PIL import Image, ImageDraw, ImageFont
from project_config import ROOT


def sheet():
    root=ROOT/'expansion'
    dest=root/'contact_sheet.png'
    cards=[]
    for v in json.loads((ROOT/'plan.json').read_bytes())['queue'][:5]:
        n=ROOT/'parts'/v['proposed_id']/'oomp_normalized'
        if not (n/'analysis/functional_blocks.yaml').is_file():
            continue
        doc=json.loads((n/'analysis/functional_blocks.yaml').read_bytes())
        cards.append((v,n/'presentation',doc))
    ink='#10142a'
    im=Image.new('RGB',(2560,180+570*len(cards)),ink)
    draw=ImageDraw.Draw(im)
    def text(x,y,s,size=32,color='#ffffff',bold=False):
        font=ImageFont.truetype('C:/Windows/Fonts/'+('arialbd.ttf' if bold else 'arial.ttf'),size)
        draw.text((x,y),s,font=font,fill=color)
    text(48,26,'OOMP    /    New project intake',56,'#43edc3',True)
    text(1940,38,'PILOT REVIEW     •     2D',36,'#b89aff',True)
    cols=[('PROJECT',42,444),('PATTERN',511,444),('PCB',982,408),('DIMENSIONS',1415,534),('PINOUT',1974,544)]
    for label,x,w in cols:text(x,122,label,30,'#dde1ff',True)
    for i,(v,media,d) in enumerate(cards):
        y=178+570*i
        draw.line((42,y,2518,y),fill='#474c64',width=2)
        text(44,y+19,v['project'],42,'#ffffff',True)
        text(1390,y+24,f"{d['short']}    /    {len(d['blocks'])} modules    /    {d['terminal_count']} terminals",32,'#a7b2d7')
        text(2220,y+21,'CHECK R6' if d['short']=='1ffad0' else d['review_status'].upper(),33,
             '#ffda32' if d['issues'] else '#43edc3',True)
        paths=['module_square.svg','pattern.svg','data/generated_data/src/board.png','images/dimensions_a4.png','images/pinout.png']
        for j,((_,x,w),name) in enumerate(zip(cols,paths)):
            p=media/name
            if not p.is_file():
                text(x,y+230,'Missing',36,'#ffda32')
                continue
            if p.suffix=='.svg':
                with pymupdf.open(stream=p.read_bytes(),filetype='svg') as pdf:
                    pix=pdf[0].get_pixmap(matrix=pymupdf.Matrix(1.5,1.5),alpha=False)
                    pic=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
            else:
                pic=Image.open(p).convert('RGBA')
            pic.thumbnail((w,444),Image.Resampling.LANCZOS)
            pad=Image.new('RGB',(w,444),'white' if j>=2 else ink)
            pad.paste(pic,((w-pic.width)//2,(444-pic.height)//2),pic if pic.mode=='RGBA' else None)
            im.paste(pad,(x,y+87))
    im.save(dest)
    im.thumbnail((1230,1540),Image.Resampling.LANCZOS)
    im.save(root/'contact_preview.png')


if __name__=='__main__':
    sheet()


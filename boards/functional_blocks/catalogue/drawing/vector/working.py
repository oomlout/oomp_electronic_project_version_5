"""Write a single vector stream per sheet to avoid quadratic per-path PDF updates."""
import pymupdf as fitz


def colour(c,stroke=False):
    return '%.4f %.4f %.4f '%c+('RG' if stroke else 'rg')


class Sheet:
    def __init__(self,page):
        self.page=page
        self.rect=page.rect
        self.out=[]
        self.h=page.rect.height
        self.links=[]
        self.fonts={}
        for name in ('helv','hebo','cour'):
            page.insert_font(fontname=name)
            self.fonts[name]=fitz.Font(name)

    def draw_rect(self,rect,fill,color=None):
        x,y,X,Y=rect
        self.out.append('%s %.3f %.3f %.3f %.3f re f'%(colour(fill),x,self.h-Y,X-x,Y-y))

    def draw_polyline(self,pts,color,width):
        stream=['%s %.3f w %.3f %.3f m'%(colour(color,True),width,pts[0][0],self.h-pts[0][1])]
        stream.extend('%.3f %.3f l'%(x,self.h-y) for x,y in pts[1:])
        self.out.extend(stream)
        self.out.append('S')

    def draw_line(self,a,b,color,width):
        self.draw_polyline([a,b],color,width)

    def draw_circle(self,pt,r,color,fill):
        x,y=pt
        y=self.h-y
        k=r*.552285
        self.out.append('%s %.3f %.3f m'%(colour(fill),x+r,y))
        for args in [(x+r,y+k,x+k,y+r,x,y+r),(x-k,y+r,x-r,y+k,x-r,y),
                     (x-r,y-k,x-k,y-r,x,y-r),(x+k,y-r,x+r,y-k,x+r,y)]:
            self.out.append('%.3f %.3f %.3f %.3f %.3f %.3f c'%args)
        self.out.append('f')

    def insert_text(self,pt,value,fontname,fontsize,color):
        self.out.append('BT %s /%s %.4f Tf %.4f %.4f Td <%s> Tj ET'%(
            colour(color),fontname,fontsize,pt[0],self.h-pt[1],value.encode('cp1252','replace').hex()))

    def insert_textbox(self,rect,value,fontname,fontsize,color):
        x,y,X,Y=rect
        line=''
        for word in value.split()+[None]:
            candidate=(line+' '+(word or '')).strip()
            if self.fonts[fontname].text_length(candidate,fontsize)>X-x or word is None:
                y+=fontsize*1.35
                if y>Y:
                    break
                self.insert_text((x,y),line,fontname,fontsize,color)
                line=word
            else:
                line=candidate

    def insert_link(self,entry):
        self.links.append(entry)

    def finish(self):
        doc=self.page.parent
        ref=doc.get_new_xref()
        doc.update_object(ref,'<<>>')
        doc.update_stream(ref,'\n'.join(self.out).encode('ascii'))
        self.page.set_contents(ref)
        for entry in self.links:
            self.page.insert_link(entry)

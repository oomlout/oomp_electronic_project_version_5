"""Recover an omitted shield contact only where the native sheet directly grounds it."""
from xml.etree import ElementTree as ET
from kicad_agents import sexpr as sx
from ...ledger.working import D,ROOT,check,digest

CASES={'c82784':('J1',),'b2b6b3':('J1','J2'),'d245e1':('J1',)}
NOTICE='USB-C shield S1 has a direct ground wire and four grounded lands per port. The XML export omits its net.'


def direct(sheet,ref):
    def prop(s,key):
        return next(p[2] for p in sx.children(s,'property') if p[1]==key)
    def xy(at):
        return tuple(map(float,at[1:3]))
    instances=sx.children(sheet,'symbol')
    part,=[s for s in instances if prop(s,'Reference')==ref]
    lib=sx.child(part,'lib_id')[1]
    check(lib=='Connector:USB_C_Receptacle_USB2.0' and not sx.child(part,'mirror')
          and sx.child(part,'at')[3]=='0','unexpected USB symbol transform')
    symbol,=[s for s in sx.children(sx.child(sheet,'lib_symbols'),'symbol') if s[1]==lib]
    pin,=[p for unit in sx.children(symbol,'symbol') for p in sx.children(unit,'pin')
          if sx.child(p,'number')[1]=='S1']
    check(sx.child(pin,'name')[1]=='SHIELD' and any(p[1]=='S1' for p in sx.children(part,'pin')),'shield declaration')
    x,y=xy(sx.child(part,'at'))
    dx,dy=xy(sx.child(pin,'at'))
    start=round(x+dx,5),round(y-dy,5)
    wires=[[xy(n)for n in sx.children(sx.child(w,'pts'),'xy')]for w in sx.children(sheet,'wire')]
    wire,=[w for w in wires if start in w]
    end,=[p for p in wire if p!=start]
    check(sum(end in w for w in wires)==1 and end[0]==start[0],'shield wire branch')
    ground,=[s for s in instances if xy(sx.child(s,'at'))==end]
    check(sx.child(ground,'lib_id')[1]=='power:GND' and prop(ground,'Value')=='GND','shield ground mismatch')
    check(not any(xy(sx.child(n,'at')) in (start,end)
                  for tag in ('no_connect','label','global_label','hierarchical_label') for n in sx.children(sheet,tag)),
          'conflicting shield endpoint')
    return dict(ref=ref,pin='S1',net='GND',pin_mm=list(start),ground_mm=list(end),ground=prop(ground,'Reference'))


def verify(row,symbols,pads):
    k=row['short']
    source=ROOT/'config/part_details'/row['project_id']/'original/working.kicad_sch'
    sheet=sx.load(source)
    path=D/'repair/native'/k/'shield.xml'
    xml=ET.parse(path)
    results=[]
    for ref in CASES[k]:
        target=next(s for s in symbols if s['reference']==ref)
        pin,=[p for p in target['pins']if p['pin']=='S1']
        sites=[p for p in pads[ref] if p['number']=='S1']
        check(len(sites)==4 and all(p['net']=='GND'for p in sites),'four ground pads required')
        check(pin['net'] is None and pin['name']=='SHIELD','changed export')
        check(xml.find(f"./components/comp[@ref='{ref}']/units/unit/pins/pin[@num='S1']") is not None
              and not any(p.get('ref')==ref and p.get('pin')=='S1' for p in xml.findall('./nets/net/node')),
              'unexpected XML shield contact')
        results.append(direct(sheet,ref))
    return dict(original=digest(source),export=digest(path),changes=results,note=NOTICE)

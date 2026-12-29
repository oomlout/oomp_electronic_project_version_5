"""Lossless input adaptations limited to the disposable comparison copy."""
import re
import shlex
from copy import deepcopy
from kicad_agents import kicad_sexpr as sx
from .sources import require


def sheet_copy(raw):
    text=raw.decode('utf-8-sig')
    changes=[]
    lines=text.splitlines()
    dated=re.fullmatch(r'(EESchema Schematic File Version [245])\s+date\s+.*',lines[0])
    if dated:
        changes.append(lines[0])
        lines[0]=dated[1]
    for i,line in enumerate(lines):
        if re.fullmatch(r'\$Descr (?:[ABCDE]|USLedger|USLegal) \d+ \d+',line):
            changes.append(line)
            lines[i]='$Descr User '+' '.join(line.split()[2:])
        if line!='$Comp':continue
        l=shlex.split(lines[i+1])
        unit=lines[i+2].split()
        if len(l)!=3 or len(unit)!=4 or not l[2].startswith('#PWR'):continue
        aliases=[]
        actual=[]
        for row in lines[i+3:]:
            if row=='$EndComp':break
            if row.startswith('AR '):aliases.append(dict(a.split('=',1) for a in shlex.split(row)[1:]))
            if row.startswith('F 0 '):actual.append(shlex.split(row)[2])
        roots=[a['Ref']for a in aliases if a['Path']=='/'+unit[3] and a['Part']==unit[1]]
        if (len(roots)==1 and actual==roots and roots[0]!=l[2] and re.fullmatch(r'#PWR\d+',roots[0])
                and any(a['Ref']==l[2] and a['Part']==unit[1] and a['Path'].endswith('/'+unit[3]) for a in aliases)):
            changes.append(dict(stamp=unit[3],instance=l[2],root=roots[0]))
            lines[i+1]='L '+l[1]+' '+roots[0]
    return ('\n'.join(lines)+'\n').encode('utf8') if changes else raw,changes


def conversion_cache(cache,dest):
    """Inline only the documented VCC spelling alias in the diagnostic reader."""
    doc=sx.parse(cache.read_text('utf8'))
    entries={s[1]:s for s in sx.children(doc,'symbol')}
    for name,source in [('power_+3.3V','power_+3V3'),('+3.3V','power_+3.3V')]:
        alternate=entries.get(name)
        parent=entries.get(source)
        if alternate and parent and sx.value(alternate,'extends')==source:break
    else:return cache
    pins=[pin for group in sx.children(parent,'symbol') for pin in sx.children(group,'pin')]
    require(len(pins)==1 and sx.value(pins[0],'name')=='+3V3','Unconfirmed parent power pin')
    require(sx.child(parent,'power') and all(s[0] in ('extends','property','embedded_fonts')
            for s in alternate[2:]),'Unsupported power alias')
    copied=deepcopy(parent)
    copied[1]=sx.q(name)
    props={s[1]:s for s in sx.children(alternate,'property')}
    for i,field in enumerate(copied[2:],2):
        if field[0]=='property' and field[1] in props:copied[i]=props.pop(field[1])
        if field[0]=='symbol':
            require(field[1].startswith(source+'_'),'Wrong power alias unit')
            field[1]=sx.q(name+field[1][len(source):])
    require(not props,'Unexpected properties in power alias')
    doc[doc.index(alternate)]=copied
    dest.write_text(sx.document(doc),'utf8')
    return dest

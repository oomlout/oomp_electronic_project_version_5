"""Independently reconstruct a single-unit legacy sheet from its checked symbol cache."""
from collections import Counter,defaultdict
from pathlib import Path
from xml.etree import ElementTree as ET
import re
from ...ledger.working import check,D,ROOT,load,digest,put,read

KINDS={'W':'power_in','w':'power_out','P':'passive','I':'input','O':'output','B':'bidirectional'}


def definitions(library):
    result={}
    for block in re.findall(r'^DEF .*?^ENDDEF',library,re.M|re.S):
        tokens=block.splitlines()[0].split()
        name=tokens[1].removeprefix('~')
        check(name not in result and tokens[7]=='1','expected one cache unit')
        pins=result[name]={}
        for line in re.findall(r'^X .*',block,re.M):
            _,key,n,x,y,_,_,_,_,u,conv,kind,*flags=line.split()
            check(u==conv=='1' and n not in pins,'ambiguous unit')
            pins[n]=(key,KINDS[kind],int(x),int(y))
        for line in re.findall(r'^ALIAS .*',block,re.M):
            for alias in line.split()[1:]:
                check(alias not in result,'ambiguous alias')
                result[alias]=pins
    return result


def positions(text,defs):
    placed={}
    stamps=set()
    for block in re.findall(r'^\$Comp\n(.*?)^\$EndComp',text,re.S|re.M):
        lines=block.strip().splitlines()
        _,sym,r=lines[0].split()
        _,unit,conv,stamp=lines[1].split()
        original=r
        if r=='#PWR?':
            r='#PWR~'+stamp
        check(unit==conv=='1' and r not in placed and stamp not in stamps,'duplicate ref, unit or stamp '+r)
        stamps.add(stamp)
        x,y=map(int,lines[2].split()[1:])
        fields={int(n):v for n,v in re.findall(r'^F (\d+) "([^"]*)"',block,re.M)}
        check(fields[0]==original and list(map(int,lines[-2].split()))==[1,x,y],'component position '+r)
        a,b,c,d=map(int,lines[-1].split())
        check(abs(a*d-b*c)==1 and a*a+b*b==c*c+d*d==1,'invalid rotation')
        pins={}
        for n,(name,kind,dx,dy) in defs[sym].items():
            pins[n]=(name,kind,(x+a*dx+b*dy,y+c*dx+d*dy))
        placed[r]=dict(symbol=sym,stamp=stamp.lower(),value=fields[1],footprint=fields.get(2,''),
                       pins=pins,at=(x,y),matrix=[a,b,c,d])
    check(len(placed)==text.count('$Comp'),'sheet scope')
    return placed


def groups(text,placed):
    graph=defaultdict(set)
    labels=defaultdict(list)
    terminals={}
    def join(p,q):
        graph[p].add(q)
        graph[q].add(p)
    for r,c in placed.items():
        if r.startswith('#'):
            check(len(c['pins'])==1 and c['value']==c['symbol'],'unsupported power graphic')
            labels[c['value']].append(next(iter(c['pins'].values()))[2])
        else:
            for n,p in c['pins'].items():
                terminals[r,n]=p[2]
    for x,y,name in re.findall(r'^Text (?:G)?Label (\d+) (\d+) .*\n(.+)$',text,re.M):
        labels[name].append((int(x),int(y)))
    joints={(int(x),int(y))for x,y in re.findall(r'^Connection ~ (\d+) (\d+)',text,re.M)}
    wires=re.findall(r'^Wire Wire Line\s+(\d+) (\d+) (\d+) (\d+)',text,re.M)
    check(len(wires)==text.count('Wire Wire Line') and wires,'incomplete wires')
    for w in wires:
        x,y,a,b=map(int,w)
        join((x,y),(a,b))
        # A crossing is not a junction unless it is explicitly marked.
        for i,j in joints:
            if min(x,a)<=i<=max(x,a) and min(y,b)<=j<=max(y,b) and (i-x)*(b-y)==(j-y)*(a-x):
                join((x,y),(i,j))
    for points in labels.values():
        for i,j in points:
            if (i,j) in graph:
                continue
            segments=[]
            for w in wires:
                x,y,a,b=map(int,w)
                if min(x,a)<=i<=max(x,a) and min(y,b)<=j<=max(y,b) and (i-x)*(b-y)==(j-y)*(a-x):
                    segments.append((x,y))
            if not segments and (i,j) in terminals.values():
                continue
            check(len(segments)==1,'ambiguous label or absent wire')
            join((i,j),segments[0])
        for point in points:
            join(point,points[0])
    components={}
    for p in list(graph)+list(terminals.values()):
        if p in components:
            continue
        queue=[p]
        while queue:
            q=queue.pop()
            if q in components:
                continue
            components[q]=p
            queue.extend(graph[q])
    nets=defaultdict(set)
    for t,pos in terminals.items():
        nets[components[pos]].add(t)
    for key,locations in labels.items():
        check(components[locations[0]] in nets,'floating label '+key)
    return nets,terminals,dict(wires=len(wires),labels=len(labels),junctions=len(joints))


def mm(p):
    return [round(x*.0254,6) for x in p]


def reconstruct(text,library,xml):
    check('Sheet 1 1' in text and len(xml.findall('design/sheet'))==1 and
          not re.search(r'^(NoConn|Wire Bus|\$Sheet|Entry|Text HLabel|Bus)',text,re.M),'unsupported sheet')
    defs=definitions(library)
    placed=positions(text,defs)
    for part in xml.findall('libparts/libpart'):
        pins=Counter((p.get('num'),p.get('name'),p.get('type')) for p in part.findall('pins/pin'))
        check(pins==Counter((n,a,b) for n,(a,b,_,_) in defs[part.get('part')].items()),'pin definition')
    graph,points,stats=groups(text,placed)
    assignments={}
    contacts=defaultdict(set)
    for net in xml.findall('nets/net'):
        name=net.get('name')
        for p in net.findall('node'):
            ref,n=p.get('ref'),p.get('pin')
            label,kind,pt=placed[ref]['pins'][n]
            check((ref,n) not in assignments and p.get('pintype')==kind,'duplicate or mismatched pin')
            assignments[ref,n]=dict(pin=n,unit='1',net=name,name=p.get('pinfunction'),point_mm=mm(pt))
            contacts[name].add((ref,n))
    check(assignments.keys()==points.keys(),'omitted terminals')
    check(sorted(map(sorted,graph.values()))==sorted(map(sorted,contacts.values())),'wire reconstruction differs')
    symbols=[]
    for item in xml.findall('components/comp'):
        r=item.get('ref')
        u=placed[r]
        check(item.findtext('tstamps')=='00000000-0000-0000-0000-0000'+u['stamp'],'stamp '+r)
        check(item.find('sheetpath').get('names')=='/' and item.find('libsource').get('part')==u['symbol']
              and item.findtext('value')==u['value'] and item.findtext('footprint','')==u['footprint'],'identity '+r)
        unit,=item.findall('units/unit')
        check(unit.get('name')=='A' and Counter(p.get('num') for p in unit.findall('pins/pin'))
              ==Counter(u['pins'].keys()),'unit '+r)
        symbols.append(dict(reference=r,symbol=u['symbol'],value=u['value'],footprint=u['footprint'],sheet='/',
            placements=[dict(page=1,unit='1',at_mm=mm(u['at']),matrix=u['matrix'],stamp=u['stamp'])],
            pins=[assignments[r,n] for n in u['pins']]))
    check(sorted(x['reference'] for x in symbols)==sorted(r for r in placed if not r.startswith('#')),'component set')
    _,w,h=re.search(r'^\$Descr (\S+) (\d+) (\d+)',text,re.M).groups()
    return dict(symbols=symbols,sheets=[dict(page=1,name='/',source='legacy sheet and symbol cache',
        size_mm=mm([int(w),int(h)]),placed_units=len(placed),**stats)],
        proof=dict(units=len(placed),terminals=len(points),nets=len(contacts),**stats))


def probe(k):
    out=load(D/'repair/recovery.json')[k]
    check(out['matches'],'unreconciled XML')
    path=ROOT/out['source_manifest']
    folder=D/'repair/exports'/k
    receipt=load(folder/'receipt.json')
    check(digest(folder/'receipt.json')==out['receipt_sha256'] and digest(path)==receipt['manifest_sha256'],'receipt')
    for name,h in receipt['outputs'].items():
        check(digest(folder/name)==h,'stale export')
    manifest=read(path)
    sources={}
    for item in manifest['files']:
        file=path.parent/item['path']
        check(digest(file)==item['sha256'],'source hash '+str(file))
        if file.suffix in ('.sch','.lib'):
            check(file.suffix not in sources,'ambiguous legacy input')
            sources[file.suffix]=file
    return reconstruct(sources['.sch'].read_text(encoding='utf8'),sources['.lib'].read_text(encoding='utf8'),
                       ET.parse(folder/'netlist.xml'))


if __name__=='__main__':
    for k,item in load(D/'repair/recovery.json').items():
        if item.get('matches'):
            try:
                print(k,probe(k)['proof'])
            except Exception as exc:
                print(k,type(exc).__name__,str(exc)[:120])

def checked(row,outcome,verify):
    k=row['short']
    folder=D/'repair/exports'/k
    manifest=ROOT/outcome['source_manifest']
    meta=read(manifest)
    original=ROOT/'config/part_details'/row['project_id']/'original'
    source,=original.rglob('*.sch')
    sheet,=[manifest.parent/i['path'] for i in meta['files'] if i['path'].endswith('.sch')]
    for item in meta['files']:
        verify(manifest.parent/item['path'],item['sha256'])
    raw=source.read_bytes()
    if outcome.get('derived'):
        check(k=='6d3a76' and len(meta['transform'])==4,'graphic alias scope')
        parent=ROOT/meta['parent_manifest']
        verify(parent,meta['parent_manifest_sha256'])
        for stamp,symbol,before,after in meta['transform']:
            block,=[x.split(b'$EndComp')[0] for x in raw.split(b'$Comp') if stamp.encode() in x]
            check(before in ('LOGO?','FD?') and block.count(before.encode())==2 and
                  ('L '+symbol+' '+before).encode() in block,'graphic symbol changed')
            raw=raw.replace(block,block.replace(before.encode(),after.encode()))
    check(raw==sheet.read_bytes(),'original sheet mismatch')
    data=probe(k)
    if outcome.get('derived'):
        components={x['reference']:x for x in data['symbols']}
        check(all(not components[new]['pins'] for _,_,_,new in meta['transform']),'graphic had pins')
    import pymupdf
    with pymupdf.open(folder/'sheets.pdf') as pdf:
        size=data['sheets'][0]['size_mm']
        check(len(pdf)==1 and all(abs(x-y*25.4/72)<.2 for x,y in zip(size,[pdf[0].rect.width,pdf[0].rect.height])),
              'legacy PDF page dimensions')
    check(data['proof']['terminals']==outcome['terminals'] and data['proof']['nets']==outcome['groups'],
          'legacy scope changed')
    data.update(legacy=outcome,source_sha256=digest(manifest),warnings=[])
    return data

"""Translate supported single-sheet Eeschema 2, 4 and 5 projects using their exact symbol cache.

No symbol substitution, guessed connectivity or recovered hierarchy. Reject unknown
records and validate the native netlist against the board before accepting a file.
"""
from decimal import Decimal
from pathlib import Path
from uuid import uuid5, NAMESPACE_URL
from xml.etree import ElementTree as ET
import hashlib, json, re, shlex, subprocess, tempfile
from kicad_agents import kicad_sexpr as sx
from kicad_agents.kicad_sexpr import q,children

ROTATION={(1,0,0,-1):0,(0,-1,-1,0):90,(-1,0,0,1):180,(0,1,1,0):270}

def mm(n):
    return str((Decimal(n)*Decimal('.0254')).quantize(Decimal('.0001')))

def effects(size,h='C',v='C',hidden=False):
    value=['effects',['font',['size',mm(size),mm(size)]]]
    anchors=[{'L':'left','R':'right','T':'top','B':'bottom'}[side] for side in [h,v] if side!='C']
    if anchors:value.append(['justify',*anchors])
    if hidden:value.append(['hide','yes'])
    return value

def power_alias(lib,ref,source,value):
    # In the older schematic the hidden power pin supplies the global name.
    # Use the explicit cached pin only for the reviewed 3.3 V spelling pair.
    if not (ref.startswith('#PWR') and lib in ('power:+3.3V','+3.3V') and value=='+3.3V' and children(source,'power')):
        return value
    pins=[p for group in children(source,'symbol') for p in children(group,'pin')]
    if len(pins)!=1 or pins[0][1]!='power_in':return value
    pin=pins[0]
    if (children(pin,'hide')==[['hide','yes']] and children(pin,'length')==[['length','0']]
            and [n[1] for n in children(pin,'name')]==['+3V3']):
        return '+3V3'
    return value


def cached_alias(name,available):
    """Resolve a single property-only legacy ALIAS using this file's local DEF."""
    from copy import deepcopy
    alias=available[name]
    extensions=children(alias,'extends')
    if not extensions:return alias
    if (len(extensions)!=1 or len(extensions[0])!=2 or
            any(field[0] not in ('property','extends','embedded_fonts') for field in alias[2:])):
        raise ValueError('Non-property alias '+name)
    parent=extensions[0][1]
    source=available.get(parent)
    if (not source or children(source,'extends') or children(source,'power')
            or not children(source,'symbol')):
        raise ValueError('Missing or unsupported local alias parent '+name)
    props={prop[1]:prop for prop in children(alias,'property')}
    if len(props)!=len(children(alias,'property')) or 'Value' not in props or props['Value'][2]!=name:
        raise ValueError('Local alias property conflict '+name)
    result=deepcopy(source)
    result[1]=q(name)
    for i,field in enumerate(result[2:],2):
        if field[0]=='property' and field[1] in props:
            result[i]=deepcopy(props.pop(field[1]))
        if field[0]=='symbol':
            if not field[1].startswith(parent+'_'):raise ValueError('Alias unit mismatch')
            field[1]=q(name+field[1][len(parent):])
    if props:raise ValueError('Unknown alias properties '+name)
    return result


def bus_entry(coords,buses,wires,key):
    """Preserve the drawn diagonal. Both endpoints must have a unique role."""
    def touches(x,y,lines):
        return any((a-x)*(b-x)<=0 and (u-y)*(v-y)<=0 and (b-a)*(y-u)==(v-u)*(x-a)
                   for a,u,b,v in lines)
    x,y,a,b=coords
    pattern=(touches(x,y,buses),touches(a,b,buses),touches(x,y,wires),touches(a,b,wires))
    if not (x!=a and abs(x-a)==abs(y-b) and pattern in ((True,False,False,True),(False,True,True,False))):
        raise ValueError('Ambiguous legacy bus entry '+str(coords))
    return ['bus_entry',['at',mm(x),mm(y)],['size',mm(a-x),mm(b-y)],
            ['stroke',['width',0],['type','default']],key]


def convert(sheet,cache):
    data=sheet.read_bytes()
    records=data.decode('utf-8-sig').splitlines()
    lines=iter(records)
    def segments(kind):
        return [tuple(map(int,records[j+1].split())) for j,r in enumerate(records) if r==kind]
    if 'Entry Wire Line' in records:
        buses=segments('Wire Bus Line')
        wires=segments('Wire Wire Line')
    if next(lines) not in ('EESchema Schematic File Version 2','EESchema Schematic File Version 4','EESchema Schematic File Version 5'):
        raise ValueError('Expected single sheet Eeschema 2, 4 or 5')
    seed=hashlib.sha256(data).hexdigest()
    def uid(key):
        return q(uuid5(NAMESPACE_URL,'oomp:'+seed+':'+str(key)))
    root=uid('root')
    entries=children(sx.parse(cache.read_text('utf8')),'symbol')
    available={s[1]:s for s in entries}
    if len(entries)!=len(available):raise ValueError('Duplicate cache symbol')
    alias=available.get('+3.3V')
    base=available.get('+3V3')
    if (alias and base and children(alias,'extends')==[['extends','+3V3']]
            and children(base,'power') and not children(base,'extends')
            and all(x[0] in ('property','extends','embedded_fonts') for x in alias[2:])):
        # Cache records explicitly alias this one power symbol. Retain its
        # metadata while inheriting all graphical units and the hidden pin.
        from copy import deepcopy
        updated=deepcopy(base)
        updated[1]=q('+3.3V')
        props={prop[1]:prop for prop in children(alias,'property')}
        for j,field in enumerate(updated[2:],2):
            if field[0]=='property' and field[1] in props:
                updated[j]=props.pop(field[1])
            elif field[0]=='symbol' and field[1].startswith('+3V3_'):
                field[1]=q('+3.3V'+field[1][4:])
        if not props:available['+3.3V']=updated
    libs=['lib_symbols']
    title=['title_block']
    doc=['kicad_sch',['version',20250114],['generator',q('oomp')],['uuid',root]]
    seen=set()
    refs=set()
    identities={}
    units=set()
    for idx,line in enumerate(lines):
        args=line.split()
        if not args or line.startswith(('LIBS:','EELAYER ','encoding ')):continue
        if line.startswith('$Descr '):
            if args[1]=='User' and len(args)==4 and all(v.isdecimal() and 1000<=int(v)<=45000 for v in args[2:]):
                paper=['paper',q('User'),mm(args[2]),mm(args[3])]
            elif args[-1]!='portrait' and args[1] in ('A4','A3','A2','A1','A0','USLetter'):
                paper=['paper',q(args[1])]
            else:raise ValueError('Paper layout')
            doc.extend([paper,title,libs])
            continue
        if line.startswith('Sheet '):
            if args!=['Sheet','1','1']:raise ValueError('Hierarchical schematic')
            continue
        if line=='$EndDescr':continue
        if args[0] in ('Title','Date','Rev','Comp') or re.fullmatch(r'Comment[1-9]',args[0]):
            k,value=shlex.split(line)
            if value:title.append(['comment',int(k[-1]),q(value)] if k.startswith('Comment') else
                       [{'Title':'title','Date':'date','Rev':'rev','Comp':'company'}[k],q(value)])
            continue
        key=['uuid',uid(idx)]
        if line=='$Comp':
            symbol=[]
            while (entry:=next(lines))!='$EndComp':symbol.append(shlex.split(entry))
            (_,lib,ref),(_,unit,style,stamp),(_,x,y)=symbol[:3]
            aliases=[dict(x.split('=',1) for x in row[1:]) for row in symbol if row[0]=='AR']
            if aliases:
                match=[a['Ref'] for a in aliases if a['Path']=='/'+stamp and a['Part']==unit]
                if len(match)!=1 or (not ref.endswith('?') and ref!=match[0]):raise ValueError('Ambiguous root annotation '+ref)
                ref=match[0]
                symbol=[row for row in symbol if row[0]!='AR']
            if (ref in ('#PWR?','#FLG?') and symbol[3][2]==ref
                    and (lib.startswith('power:') or (lib in available and children(available[lib],'power')))):
                # Hidden sheet-local power symbols have no PCB reference.
                ref=ref[:-1]+str(100000+idx)
                symbol[3][2]=ref
            values={int(row[1]):row[2] for row in symbol[3:-2] if row[0]=='F'}
            # A secondary power unit may omit the package given on the first unit.
            footprint=values.get(2,'')
            if not footprint and ref in identities and int(unit)>1:
                footprint=identities[ref][2]
            identity=(lib,values[1],footprint)
            if (ref.endswith('?') or (ref,unit) in units or style!='1' or not unit.isdigit() or int(unit)<1
                    or symbol[-2]!=[unit,x,y] or identities.setdefault(ref,identity)!=identity):
                raise ValueError('Ambiguous reference, unit or alternate '+ref)
            units.add((ref,unit))
            refs.add(ref)
            # KiCad-CLI escapes colons in some archived DEF names. Other
            # writers store the already flattened underscore spelling.
            options={lib.replace(':','_'),lib.replace(':','{colon}')} & available.keys()
            if not options:raise ValueError('Missing exact cache symbol '+lib)
            if len(options)!=1:raise ValueError('Ambiguous exact cache symbol '+lib)
            name=options.pop()
            source=cached_alias(name,available)
            if name not in seen:
                seen.add(name)
                libs.append([source[0],q('cache:'+name),*source[2:]])
            matrix=tuple(map(int,symbol[-1]))
            mirror={(1,0,0,1):'x',(-1,0,0,-1):'y'}.get(matrix)
            # KiCad applies the Y mirror to the rotated coordinates.
            if matrix==(0,1,-1,0):
                mirror,rot='y',90
            elif matrix==(0,-1,1,0):
                mirror,rot='y',270
            elif mirror:
                rot=0
            elif matrix in ROTATION:
                rot=ROTATION[matrix]
            else:raise ValueError('Unsupported transform '+str(matrix))
            obj=['symbol',['lib_id',q('cache:'+name)],['at',mm(x),mm(y),rot],['unit',int(unit)],['in_bom','yes'],['on_board','yes'],key]
            if mirror:obj.insert(3,['mirror',mirror])
            fields=[]
            for row in symbol[3:-2]:
                kind,num,value,orient,xx,yy,size,hide,h,v,*extra=row
                if kind!='F' or hide not in ('0000','0001') or orient not in ['H','V'] or v[1:] not in ('NN','IN','NB','IB'):
                    raise ValueError('Unsupported field formatting '+ref)
                property_name=['Reference','Value','Footprint','Datasheet'][int(num)] if int(num)<4 else extra[0]
                fields.append(property_name)
                font=effects(size,h,v[0],hide=='0001')
                if v[1]=='I':font[1].append(['italic','yes'])
                if v[2]=='B':font[1].append(['bold','yes'])
                if property_name=='Value':
                    canonical=power_alias(lib,ref,source,value)
                    if canonical!=value:
                        obj.append(['property',q('Legacy label'),q(value),['at',mm(xx),mm(yy),0],effects(size,h,v[0],True)])
                        value=canonical
                obj.append(['property',q(property_name),q(value),['at',mm(xx),mm(yy),(rot+(orient=='V')*90)%180],font])
            if fields[:2]!=['Reference','Value'] or symbol[3][2]!=ref:raise ValueError('Field identity '+ref)
            has_unit=False
            for unit_symbol in children(source,'symbol'):
                _,which,body=unit_symbol[1].rsplit('_',2)
                if which not in ('0',unit) or body not in ('0','1'):continue
                if which==unit:has_unit=True
                for pin in children(unit_symbol,'pin'):
                    number=children(pin,'number')[0][1]
                    obj.append(['pin',number,['uuid',uid(ref+':'+unit+':'+number)]])
            if not has_unit and unit!='1':raise ValueError('Missing unit '+unit+' of '+ref)
            obj.append(['instances',['project',q('working'),['path',q('/'+root),['reference',q(ref)],['unit',int(unit)]]]])
            doc.append(obj)
        elif line=='Entry Wire Line':
            doc.append(bus_entry(tuple(map(int,next(lines).split())),buses,wires,key))
        elif line in ('Wire Wire Line','Wire Bus Line','Wire Notes Line','Wire Notes Line style solid'):
            x,y,a,b=next(lines).split()
            doc.append([{'Wire':'wire','Bus':'bus','Notes':'polyline'}[args[1]],['pts',['xy',mm(x),mm(y)],['xy',mm(a),mm(b)]],
                        ['stroke',['width',0],['type','solid' if line.endswith('style solid') else 'default']],key])
        elif args[0] in ('Connection','NoConn'):
            _,_,x,y=args
            doc.append(['junction' if args[0]=='Connection' else 'no_connect',['at',mm(x),mm(y)],key])
        elif args[:2]==['Text','GLabel']:
            _,kind,x,y,orientation,size,direction,*style=args
            shape={'Input':'input','Output':'output','BiDi':'bidirectional','3State':'tri_state','UnSpc':'passive'}[direction]
            if style!=['~','0']:raise ValueError('Unsupported global label style')
            doc.append(['global_label',q(next(lines)),['shape',shape],['at',mm(x),mm(y),int(orientation)*90],
                       effects(size,'L' if int(orientation)<2 else 'R'),key])
        elif args[:2] in (['Text','Label'],['Text','Notes']):
            _,kind,x,y,orientation,size,*style=args
            if (len(style)!=2 or style[0] not in ('~','Italic') or not style[1].isdigit()
                    or int(style[1])>int(size)):raise ValueError('Text style')
            typography=effects(size,'L' if int(orientation)<2 else 'R','B')
            if style[0]=='Italic':typography[1].append(['italic','yes'])
            if int(style[1]):typography[1].append(['thickness',mm(style[1])])
            value=next(lines).replace('\\n','\n')
            doc.append(['label' if kind=='Label' else 'text',q(value),['at',mm(x),mm(y),int(orientation)*90],
                        typography,key])
        elif line=='$Bitmap':
            import base64
            pos,x,y=next(lines).split()
            tag,scale=next(lines).split()
            if (pos,tag,next(lines))!=('Pos','Scale','Data') or not 0<float(scale)<100:
                raise ValueError('Unexpected legacy image metadata')
            chunks=[]
            while (hexline:=next(lines))!='EndData':
                chunks.append(bytes.fromhex(hexline))
            image=b''.join(chunks)
            if not image.startswith(b'\x89PNG\r\n\x1a\n') or next(lines)!='$EndBitmap':
                raise ValueError('Unexpected legacy image')
            w,h=[int.from_bytes(image[a:a+4],'big') for a in (16,20)]
            if not (w*h and w*h<=20000000):raise ValueError('Review legacy image size')
            doc.append(['image',['at',mm(x),mm(y)],['scale',scale],key,['data',q(base64.b64encode(image).decode('ascii'))]])
        elif line=='$EndSCHEMATC':
            if not refs or list(lines):raise ValueError('Empty sheet or trailing records')
            doc.append(['sheet_instances',['path',q('/'),['page',q('1')]]])
            return sx.document(doc),refs
        else:raise ValueError('Unsupported legacy record '+line[:64])
    raise ValueError('No schematic terminator')

def project_settings(pro,source=None):
    import configparser
    parser=configparser.ConfigParser(interpolation=None,strict=True)
    parser.read_string('[root]\n'+pro.read_text('utf-8-sig'))
    rules={}
    for old,new in [('MinTrackWidth','min_track_width'),('MinViaDiameter','min_via_diameter'),
                    ('MinViaDrill','min_through_hole_diameter'),('MinHoleToHole','min_hole_clearance'),
                    ('MinMicroViaDiameter','min_microvia_diameter'),('MinMicroViaDrill','min_microvia_drill')]:
        if parser.has_option('pcbnew',old):rules[new]=parser.getfloat('pcbnew',old)
    classes=[]
    for name in parser.sections():
        if name.startswith('pcbnew/Netclasses/'):
            policy=dict(name=parser.get(name,'Name'))
            for old,new in [('Clearance','clearance'),('TrackWidth','track_width'),('ViaDiameter','via_diameter'),
                            ('ViaDrill','via_drill'),('uViaDiameter','microvia_diameter'),('uViaDrill','microvia_drill'),
                            ('dPairWidth','diff_pair_width'),('dPairGap','diff_pair_gap'),('dPairViaGap','diff_pair_via_gap')]:
                if parser.has_option(name,old):policy[new]=parser.getfloat(name,old)
            classes.append(policy)
    if not classes and source:
        # Older projects keep the entire net class in the PCB. Only accept a
        # complete, named policies with a Default. Never infer assignments or units.
        groups=children(sx.parse(source.read_text('utf-8-sig')),'net_class')
        if groups and groups[0][1]=='Default' and len({g[1] for g in groups})==len(groups):
            for policy_group in groups:
                fields={'clearance':'clearance','trace_width':'track_width','via_dia':'via_diameter',
                        'via_drill':'via_drill','uvia_dia':'microvia_diameter','uvia_drill':'microvia_drill'}
                # KiCad 5 board-only projects can carry both differential pair defaults.
                pair={'diff_pair_width','diff_pair_gap'}
                present=pair.intersection(item[0] for item in policy_group[3:] if isinstance(item,list) and item)
                if present:
                    if present!=pair:raise ValueError('Incomplete differential pair defaults')
                    fields.update({key:key for key in pair})
                policy={'name':policy_group[1]}
                for item in policy_group[3:]:
                    if not isinstance(item,list) or len(item)!=2:raise ValueError('Malformed PCB net class')
                    key,value=item
                    if key=='add_net':continue
                    if key not in fields or fields[key] in policy or not re.fullmatch(r'\d+(?:\.\d+)?',value):
                        raise ValueError('Review legacy net class field '+key)
                    policy[fields[key]]=float(value)
                if len(policy)!=len(fields)+1:raise ValueError('Incomplete PCB net class')
                classes.append(policy)
    if not classes or classes[0]['name']!='Default':raise ValueError('Review legacy net classes')
    assignments=[]
    if len(classes)>1:
        if not source:raise ValueError('Require original PCB net class assignments')
        tree=sx.parse(source.read_text('utf8'))
        groups=children(tree,'net_class')
        if sorted(c[1] for c in groups)!=sorted(c['name'] for c in classes):
            raise ValueError('Mismatched legacy net classes')
        assigned=set()
        for group in groups:
            if group[1]=='Default':continue
            for _,net in children(group,'add_net'):
                if not re.fullmatch(r'(?:[+a-zA-Z0-9_./-]+|Net-[(][A-Za-z0-9_-]+-Pad[0-9]+[)])',net):
                    raise ValueError('Review translated net pattern')
                if net in assigned:raise ValueError('Repeated net class member '+net)
                assigned.add(net)
                assignments.append(dict(netclass=group[1],pattern=str(net)))
    return dict(meta=dict(filename='working.kicad_pro',version=1),board=dict(design_settings=dict(rules=rules)),
                net_settings=dict(classes=classes,netclass_patterns=assignments))

def validate_netlist(path,refs,board):
    xml=ET.parse(path)
    comp={c.get('ref') for c in xml.findall('./components/comp')}
    expected={r for r in refs if not r.startswith('#')}
    if comp!=expected:raise ValueError('Missing symbols '+repr(comp^expected)[:150])
    def group(values):
        return sorted(sorted(s) for s in values if len(s)>1)
    sheet=group({(nd.get('ref'),nd.get('pin')) for nd in n.findall('node')} for n in xml.findall('./nets/net'))
    pcb=sx.parse(board.read_text('utf8'))
    signals={}
    for fp in children(pcb,'footprint'):
        ref=next(p[2] for p in children(fp,'property') if p[1]=='Reference')
        for pad in children(fp,'pad'):
            for net in children(pad,'net'):
                if net[-1] and net[-1]!='0':signals.setdefault(net[-1],set()).add((ref,pad[1]))
    if not sheet or sheet!=group(signals.values()):
        raise ValueError('Legacy netlist differs from PCB pad groups')
    return dict(references=len(comp),nets=len(sheet),connected_pins=sum(map(len,sheet)),
                membership_sha256=hashlib.sha256(json.dumps(sheet).encode()).hexdigest())

def upgrade(folder,cli,source=None,*,recovery=None):
    if folder.name!='original_converted' or folder.parent.name!='publish':
        raise ValueError('Only in unpublished conversion workspace')
    def execute(*args):
        result=subprocess.run([str(cli),*map(str,args)],capture_output=True,timeout=90,
                              creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
        if result.returncode:raise ValueError('KiCad conversion failed '+repr(result.stderr[-300:]))
    with tempfile.TemporaryDirectory(prefix='eeschema4-') as temp:
        work=Path(temp)
        path=work/'working.kicad_sch'
        lib=work/'cache.kicad_sym'
        if recovery:
            from boards.ingestion.legacy_recovery.production.library import translate,confirm
            translated,refs=translate(recovery,folder,work)
        else:
            execute('sym','upgrade','-o',lib,folder/'working-cache.lib')
            translated,refs=convert(folder/'working.sch',lib)
        path.write_text(translated,encoding='utf8')
        pro=work/'working.kicad_pro'
        native=folder/'working.kicad_pro'
        if native.is_file():
            data=json.loads(native.read_bytes())
            classes=data.get('net_settings',{}).get('classes',[])
            if not classes or classes[0].get('name')!='Default':raise ValueError('Check native project settings')
            pro.write_bytes(native.read_bytes())
        else:
            pro.write_text(json.dumps(project_settings(folder/'working.pro',source),indent=2,allow_nan=False)+'\n',encoding='utf8')
        settings=json.loads(pro.read_bytes())['net_settings']
        if not native.exists() and settings['netclass_patterns']:
            actual=sx.parse((folder/'working.kicad_pcb').read_text('utf8'))
            nets={n[-1] for n in children(actual,'net')}
            nets.update(n[-1] for f in children(actual,'footprint') for p in children(f,'pad') for n in children(p,'net'))
            if any(a['pattern'] not in nets for a in settings['netclass_patterns']):
                raise ValueError('Converted net class refers to missing net')
        listing=work/'connections.xml'
        execute('sch','export','netlist','--format','kicadxml','-o',listing,path)
        record=validate_netlist(listing,refs,folder/'working.kicad_pcb')
        if recovery:
            record['symbol_recovery']=confirm(recovery,source,listing,refs)
        record['project_source']='working.kicad_pro' if native.is_file() else 'working.pro'
        record['source_format']=(folder/'working.sch').read_bytes().splitlines()[0].decode('ascii')
        record['review']='Cache-based schematic translation. Review legacy project settings and text positioning.'
        for f in (path,pro):
            (folder/f.name).write_bytes(f.read_bytes())
            record[f.name]=hashlib.sha256(f.read_bytes()).hexdigest()
        (folder/'legacy_sheet.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
        return record


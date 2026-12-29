"""Bind curated packets or derive provisional leaves with explicit electrical evidence."""
import re
from collections import defaultdict,Counter
from math import dist
from ...common.working import CONFIG, read
from ...analysis.working import analyze, check, key
from ..ledger.working import HERE, packet
from ..intake.working import collect, connected

RULES=[(f'{group}/{role}',re.compile(regex,re.I)) for group,roles in read(CONFIG/'taxonomy.yaml').items()
       for role,regex in roles.items() if regex]
RAIL=re.compile(r'^(?:VCC|VIN|VDD|VBAT|VBUS|VOUT|VUSB|AVDD|DVDD|[+]?\d+([.]\d+)?V\d*)($|[_/])',re.I)
GND=re.compile(r'^(?:[AD]?GND|VSS|0V)$',re.I)
COLORS={'physical':'#526476','power':'#ad4c27','analog':'#087c69','digital':'#305eb0',
        'display':'#98406f','control':'#6346a1','unknown':'#63676d'}
CATEGORIES={'connector':'physical','test':'physical','mechanical':'physical','power_supply':'power',
            'protection':'power','battery':'power','analog':'analog','sensor':'analog','audio':'analog',
            'display':'display','indicator':'display','drive':'control','input':'control','unresolved':'unknown'}


def role(ref,c):
    # A project library prefix (e.g. TinyFPGA:FCI-Micro-USB) is not the part.
    text=' '.join(str(c.get(k) or '').split(':')[-1] for k in ('value','symbol','footprint','oomp_id')).upper()
    nets=[p['net'].lstrip('/') for p in c['pins'] if connected(p['net'])]
    power=any(RAIL.match(n) for n in nets)
    ground=any(GND.match(n) for n in nets)
    if re.match('^C[0-9]',ref):
        if ground and power:
            return 'power_supply/bypass'
        if any(re.search('XTAL|OSC',n) for n in nets):
            return 'clock/load_capacitor'
        return 'analog/capacitor'
    if re.match('^R[0-9]',ref):
        if power and any(re.search('SDA|SCL',n) for n in nets):
            return 'communication/i2c_pullup'
        if any(re.search('RESET|NRST',n) for n in nets):
            return 'programming/reset_bias'
        return 'analog/'+('rail_bias' if power or ground else 'resistor')
    if re.match('^TP[0-9]',ref) or 'TESTPOINT' in text:
        return 'test/contact'
    if re.match('^J[0-9]',ref) and 'USB' in text:
        return 'connector/usb'
    if 'MIC5504' in text:
        return 'power_supply/linear_regulator'
    if 'TLV62569' in text:
        return 'power_supply/switching_converter'
    if re.search(r'\bAPA102',text):
        return 'indicator/addressable_led'
    if re.match(r'^(?:FID|FD)\d+$',ref) and not nets:
        return 'mechanical/fiducial'
    if re.match(r'^JP\d+$',ref) and re.search(r'M\d+SIP|HEADER|PINHD|CONN_0',text):
        return 'connector/header'
    if re.search('JUMPER|SOLDER_BRIDGE',text) or ref.startswith('SJ'):
        return 'configuration/strap'
    if re.search('STEMMA|QWIIC|JST.SH',text) and len(nets)==4 and any('SDA' in n for n in nets):
        return 'connector/i2c'
    for path,regex in RULES:
        if regex.search(text):
            return path
    for prefix,path in [('J|P|JP|X|CONN','connector/contact'),('L','power_supply/inductor'),('D','analog/diode'),
                        ('Q','analog/transistor'),('SW|S','input/switch'),('F','protection/fuse')]:
        if re.match('^('+prefix+')[0-9]',ref):
            return path
    return 'unresolved/device'


def automatic(row,parts):
    roles={r:role(r,c) for r,c in parts.items()}
    nets={r:{p['net'] for p in c['pins'] if connected(p['net'])} for r,c in parts.items()}
    members=defaultdict(list)
    for r,ns in nets.items():
        for n in ns:
            members[n].append(r)
    owners={}
    for r,path in roles.items():
        # Only claim series pairing on a private two-terminal junction.
        if path.startswith('analog/') and re.match(r'^R\d',r):
            targets={other for n in nets[r] if len(members[n])==2 for other in members[n]
                     if other!=r and roles[other]=='indicator/status' and not RAIL.match(n) and not GND.match(n)}
            if len(targets)==1:
                owners[r]=next(iter(targets))
        if path=='power_supply/bypass':
            possible=[(dist(parts[r]['pad_centroid_mm'],parts[o]['pad_centroid_mm']),o)
                for o in parts if roles[o].split('/')[0] in ('sensor','controller','memory','communication','drive')
                and len(parts[o]['pins'])>=4 and nets[r] and nets[r]<=nets[o]]
            possible.sort()
            if possible and possible[0][0]<6 and (len(possible)==1 or possible[1][0]>possible[0][0]*1.5):
                owners[r]=possible[0][1]
    nodes=[]
    nested={}
    for r in sorted(parts):
        if r in owners:
            continue
        refs=[r]+sorted(x for x,o in owners.items() if o==r)
        path=roles[r]
        title=path.split('/')[-1].replace('_',' ').capitalize()
        nodes.append([path,title,refs,parts[r]['value'] or parts[r]['symbol']])
        if len(refs)>1:
            nested['B'+str(len(nodes))]=[dict(module=roles[x].replace('/','_'),label=x,refs=[x],
                note='Grouping inferred from nets and placement. Verify function.') for x in refs]
    return dict(title=row['title'],family='catalogue',nodes=nodes,edges=[],nested=nested,
        note='Preliminary roles from component identifiers, pad groups and placement.',
        check='Confirm functional roles, device identity and assembly options from the source.')


def pattern(row,d):
    if row['short']=='489b92':
        return ['board_pattern','host_shield','microbit','weather',row['owner'].lower()]
    if row['wave']=='R' and not d['evidence']['schematic_sha256']:
        return ['board_pattern','unclassified','pcb_only']
    paths={b['category_path'].split('/')[0] for b in d['blocks']}
    nets={n.upper() for b in d['blocks'] for n in b['terminals']}
    def has(s):
        return any(s in n for n in nets)
    bus='i2c' if has('SCL') and has('SDA') else 'spi' if (has('SCK') or has('SPI_CLK')) and (has('MOSI') or has('MISO')) else ''
    selected={'59779d':'mcu_breakout','35ae98':'power_converter','aa39e5':'usb_uart',
              '69ca77':'motor_driver','4cad27':'display_breakout','af098b':'security_module'}
    if row['short'] in ('4dc7a7','4afe56'):
        kind='touch_input' if row['short']=='4dc7a7' else 'realtime_clock'
        return ['board_pattern',kind]+([bus] if bus else [])+[row['owner'].lower()]
    if row['short'] in ('90f004','a43686','7970c5'):
        return ['board_pattern','sensor_breakout','i2c',row['owner'].lower()]
    if row['wave']=='B':
        kind=selected.get(row['short'],'sensor_breakout')
    elif not paths:
        kind='unclassified'
    else:
        kind=next((name for p,name in [('controller','mcu_breakout'),('drive','driver'),('sensor','sensor_breakout'),
            ('display','display_breakout'),('memory','memory'),('battery','battery'),('communication','interface'),
            ('audio','audio'),('input','input')] if p in paths),'mixed')
        if paths=={'connector'}:
            kind='passive_adapter'
    if row['short']=='af098b':
        check(any('/spi/' in b['category_path'] for b in d['blocks']) and has('SPI_CLK'),'TPM interface')
        bus='spi'
    return ['board_pattern',kind]+([bus] if bus else [])+[row['owner'].lower()]


def diagram_edges(edges, parts, routes=None):
    """Resolve auto-generated PCB names only with identical schematic endpoints."""
    schematic=defaultdict(set)
    copper=defaultdict(set)
    for ref,item in parts.items():
        for p in item['pins']:
            endpoint=ref,p['pin'],p['unit']
            schematic[p['net']].add(endpoint)
            for net in p['pcb_nets']:copper[net].add(endpoint)
    names={}
    for edge in edges:
        for net in edge[3:]:
            if net in schematic or len(copper[net])<2:continue
            if routes is not None:
                endpoints={ref+'.'+pin for ref,pin,unit in copper[net]}
                if endpoints!=set(routes.get(net,{}).get('terminals',[])):continue
            anonymous=net.startswith('Net-(') or re.fullmatch(r'N\$[0-9]+',net)
            if not anonymous and '{slash}' not in net:continue
            candidates=[name for name,terms in schematic.items() if name
                        and (name.startswith('Net-(') if anonymous else name==net.replace('{slash}','/'))
                        and terms==copper[net] and name not in copper]
            if len(candidates)==1 and not any(pins & copper[net] for other,pins in copper.items() if other!=net):
                names[net]=candidates[0]
    return [[a,b,title,*[names.get(net,net) for net in nets]] for a,b,title,*nets in edges],names


def partition(row,seen,decision):
    path=packet(row)/'proposal.yaml'
    if row['wave']=='Next':
        from ...common.working import ROOT
        path=ROOT/'config/part_details'/row['project_id']/'functional_blocks.yaml'
        spec=read(path) if path.exists() else {}
        decision=spec.get('decision',decision)
    else:
        spec=read(path)[row['short']] if path.exists() else {}
    evidence,routing,issues=collect(row,seen,decision,spec)
    from ..overlay.working import repair,TARGETS
    from ..families.working import active,detail
    if row['short'] in TARGETS or detail(row).get('overlay'):
        evidence,routing,issues=repair(row,seen,decision,spec,evidence,issues)
    parts=evidence[4]
    info={}
    if row['wave']=='D':
        from ..adapters.working import prepare,mappings
        info=prepare(row,parts,issues)
    if active(row):
        from ..families.working import prepare as family_prepare
        info=family_prepare(row,parts,issues)
    if not spec:
        spec=automatic(row,parts)
        if row['wave'] not in ('B','R') or active(row):
            from ..derive.working import derive,CONFLICTS
            spec=derive(row,parts,spec,role,RAIL,GND)
            from ..corrections.working import correct
            spec=correct(row,parts,spec,issues)
            if row['short'] in CONFLICTS:
                issues.append('Device identity disagreement '+CONFLICTS[row['short']][1])
    if evidence[-1].get('source_overlay'):
        warning='Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.'
        if row['short']=='489b92':
            warning='J10 DTR lands share package copper, no external DTR net. '+warning
        spec['note']=warning
        spec['check']=warning
    if 'identity' in decision:
        for node in spec['nodes']:
            if decision['reference'] in node[2].split():
                node[1]=decision['label']
                node[3]=decision['identity']+' per project owner'
        spec['check']=decision['check']
    renamed={}
    if row['wave']=='Next' and spec.get('edges'):
        edges,renamed=diagram_edges(spec['edges'],parts,routing['routes'])
        if renamed:spec=dict(spec,edges=edges)
    d,*_=analyze(dict(row,id=row['project_id']),spec,evidence=evidence)
    if renamed:d['diagram_net_aliases']=renamed
    d.update(schema=2,routing=routing,issues=issues,pattern_path=pattern(row,d),
        membership_method='proposal' if path.exists() else 'machine',outline=seen[1].get('outline',[]),
        holes=[h for h in seen[1].get('holes',[]) if h.get('plating')=='unplated'])
    if row['wave']=='D':
        d['connector_map']=mappings(d)
        if 'pattern' in info and info['pattern']!=d['pattern_path'][1]:
            d['pattern_path']=['board_pattern',info['pattern'],row['owner'].lower()]
        if 'note' in info:
            d['observations']=info['note']
        if issues:
            d['review_required']=' | '.join(issues)
        if 'mechanical' in info:
            check(not parts and not d['blocks'] and not issues,'mechanical evidence drift')
            d.update(observations=info['mechanical'],review_required='Mechanical evidence only. No electrical assignment.',
                     pattern_path=['board_pattern','non_electrical','mechanical'])
    if active(row):
        from ..families.working import update
        update(d,info,row)
    if row['wave']=='Next':
        path=spec.get('pattern',d['pattern_path'][:-1])
        check(path[0]=='board_pattern' and all(re.fullmatch('[a-z0-9_]+',v) for v in path),'invalid pattern')
        d['pattern_path']=path
    d['board_pattern']='_'.join(d['pattern_path'])
    if not d['outline']:
        d['coordinates']='Absolute PCB coordinates, mm. No verified outline.'
    expected=Counter((r,p['unit'],p['pin']) for r,c in parts.items() for p in c['pins'])
    check(all(v==1 for v in expected.values()),'duplicate terminal identity')
    assigned=Counter()
    for block in d['blocks']:
        refs=[block['primary'],*block['supporting']]
        cat=CATEGORIES.get(block['category_path'].split('/')[0],'digital')
        block.update(category=cat,color=COLORS[cat])
        subroles={}
        for index,child in enumerate(block.get('nested',[]),1):
            for ref in child['refs']:
                check(ref in refs,'unknown nested reference '+ref)
                for p in parts[ref]['pins']:
                    units=child.get('units',{}).get(ref)
                    if units is not None and p['unit'] not in units:
                        continue
                    k=(ref,p['unit'],p['pin'])
                    check(k not in subroles,'ambiguous nested membership '+ref)
                    subroles[k]=str(index)+'_'+child['module']
        for r in refs:
            for p in parts[r]['pins']:
                if r in block['units'] and p['unit'] not in block['units'][r]:
                    continue
                k=(r,p['unit'],p['pin'])
                p['leaf']=block['id']+('/'+subroles[k] if k in subroles else '')
                assigned[(r,p['unit'],p['pin'])]+=1
        block['signatures']['routing']=key([routing['routes'].get(n,{}).get('layer_mm') for n in block['pcb_nets']])
        block['signatures']['schematic']=key([parts[r]['placements'] for r in refs])
    check(assigned==expected,'leaf conservation')
    d['terminal_count']=sum(expected.values())
    d['review_status']='non-electrical' if info.get('mechanical') else 'proposed'
    return d

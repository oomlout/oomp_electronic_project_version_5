"""Separate source-side terminal and navigation checks with no allocation or generation."""
import xml.etree.ElementTree as ET
from collections import Counter,defaultdict
from pathlib import Path
import sys, time
from kicad_agents import sexpr as sx
from ..ledger.working import D,ROOT,inventory,base,current,load,put,digest,check,utc


def groups(table):
    return {tuple(sorted(group)) for group in table.values() if len(group)>1}


def native(path):
    pcb=sx.load(path)
    table=defaultdict(set)
    for fp in sx.board_footprints(pcb):
        ref=next((p[2] for t in ('property','fp_text') for p in sx.children(fp,t)
                  if len(p)>2 and str(p[1]).lower()=='reference'),None)
        for pad in sx.children(fp,'pad'):
            net=sx.child(pad,'net')
            if net and len(net)>1 and ref and pad[1]:
                table[str(net[1])].add((str(ref),str(pad[1])))
    return table


def eagle(path,aliases):
    def alias(ref):
        return aliases.get(ref,ref)
    pcb=defaultdict(set)
    for net in ET.parse(path/'working.brd').findall('.//board/signals/signal'):
        for p in net.findall('contactref'):
            pcb[net.get('name')].add((alias(p.get('element')),p.get('pad')))
    xml=ET.parse(path/'working.sch')
    devices={(lib.get('name'),ds.get('name'),x.get('name')):
        {(c.get('gate'),c.get('pin')):c.get('pad','').split() for c in x.findall('./connects/connect')}
        for lib in xml.findall('.//libraries/library') for ds in lib.findall('./devicesets/deviceset')
        for x in ds.findall('./devices/device')}
    refs={p.get('name'):devices[p.get('library'),p.get('deviceset'),p.get('device')]
          for p in xml.findall('.//parts/part')}
    sch=defaultdict(set)
    for n in xml.findall('.//nets/net'):
        for p in n.findall('.//pinref'):
            ref=p.get('part')
            for number in refs[ref].get((p.get('gate'),p.get('pin')),[]):
                sch[n.get('name')].add((alias(ref),number))
    return pcb,sch


def audit(row):
    start=time.monotonic()
    folder=base(row)
    path=folder/'analysis/functional_blocks.yaml'
    doc=load(path)
    check(row['project_id']==doc['project_id'],'ID')
    origin=ROOT/'config/part_details'/row['project_id']/'original'
    problems=[]
    ev=doc['evidence']
    for f,h in ev['files'].items():
        check(digest(ROOT/f)==h,'source changed '+f)
    if ev.get('placed_legacy'):
        from ..recovery.placed.working import probe
        symbols=probe(row['short'])
        check(symbols['proof']==ev['placed_legacy'],'legacy wire proof changed')
        for sym in symbols['symbols']:
            r=ev['schematic_to_pcb'].get(sym['reference'],sym['reference'])
            if sym['pins']:
                check(sym['placements']==doc['components'][r]['placements'],'placement drift')
    else:
        symbols=load(folder/'mcp_assets/schematic/netlist.json')
    from ..recovery.units.working import CASES as UNIT_CASES,recover
    if row['short'] in UNIT_CASES:
        restored,proof=recover(row,symbols)
        check(proof==ev['recovered_placements'],'gate proof changed')
        for sym in restored:
            ref=sym['reference']
            if ref in UNIT_CASES[row['short']]:
                r=ev['schematic_to_pcb'].get(ref,ref)
                check(sym['placements']==doc['components'][r]['placements'],'cross-sheet placement drift')
    raw=defaultdict(set)
    expected=Counter()
    for symbol in symbols['symbols']:
        r=ev['schematic_to_pcb'].get(symbol['reference'],symbol['reference'])
        for p in symbol['pins']:
            expected[r,p.get('unit'),p['pin']]+=1
            if p['net'] and not p['net'].startswith('unconnected-'):
                raw[p['net']].add((r,p['pin']))
    if row['source']=='Eagle':
        with (origin/'working.brd').open('rb') as stream:
            binary=stream.read(2) in (b'\x10\x00',b'\x10\x80')
        if binary:
            pcb=native(folder/'original_converted/working.kicad_pcb')
            sch=raw
            problems.append('Binary originals cannot be independently reconciled with XML reader')
        else:
            pcb,sch=eagle(origin,ev['eagle_aliases'])
    else:
        pcb=native(origin/'working.kicad_pcb')
        sch=raw
        if (origin/'working.kicad_sch').exists():
            if digest(origin/'working.kicad_sch')!=digest(folder/'original_converted/working.kicad_sch'):
                problems.append('native schematic copy differs')
    from ..recovery.shield.working import CASES as SHIELDS,verify as verify_shield
    shield=None
    if row['short'] in SHIELDS:
        shield=verify_shield(row,symbols['symbols'],{r:c['pads'] for r,c in doc['components'].items()})
        check(shield==ev['grounded_shields'],'shield evidence changed')
        extra={(x['ref'],x['pin']) for x in shield['changes']}
        check(pcb['GND']-raw['GND']==extra and not raw['GND']-pcb['GND'],'unexpected native ground difference')
        corrected={n:set(pairs) for n,pairs in raw.items()}
        corrected['GND'].update(extra)
        actual={(r,p['pin']) for r,c in doc['components'].items() for p in c['pins'] if p['net']=='GND'}
        check(actual==pcb['GND'] and groups(corrected)==groups(pcb),'native ground reconstruction')
        sch=corrected
    implicit=[]
    if row['source']=='Eagle':
        from ..implicit.working import expand
        implicit=expand(origin,row['short'],pcb,sch)
    diffs={}
    for name,a,b in [('schematic_to_export',sch,raw),('board_to_export',pcb,raw)]:
        extra=groups(a)^groups(b)
        if extra:
            diffs[name]=sorted(extra)
            problems.append(name)
    resolved={'implicit_power':implicit} if implicit else {}
    if shield:
        check(set(diffs)=={'board_to_export','schematic_to_export'},'expected export delta')
        resolved.update(native_shields=shield,export_discrepancies=diffs,source_verified=True)
        problems=[p for p in problems if p not in diffs]
    if ev.get('source_overlay'):
        check(row['source']=='Eagle','unexpected source')
        pins={(r,p['pin']):p['net'] for r,c in doc['components'].items() for p in c['pins']}
        exported={(ev['schematic_to_pcb'].get(s['reference'],s['reference']),p['pin']):p['net']
                  for s in symbols['symbols'] for p in s['pins']}
        check(set(pins)==set(exported),'overlay export correspondence')
        check([(r,n,exported[r,n],value) for (r,n),value in sorted(pins.items()) if exported[r,n]!=value]==
            sorted((x['ref'],x['pin'],x['exported'],x['original']) for x in ev['source_overlay']['changes']),'overlay delta')
        corrected=defaultdict(set)
        for pair,name in pins.items():
            if name and not name.startswith('unconnected-'):
                corrected[name].add(pair)
        check(corrected==sch and sorted(map(sorted,sch.values()))==sorted(map(sorted,pcb.values())),'source reconstruction')
        check(implicit==ev['source_overlay'].get('implicit_power',[]),'power expansion changed')
        resolved.update(export_discrepancies=diffs,source_verified=True)
        problems=[x for x in problems if x not in diffs]
    assigned=Counter()
    ownership=defaultdict(set)
    names=set()
    for b in doc['blocks']:
        names.add(b['id'])
        if b['category_path'].startswith('unresolved/'):
            problems.append('unresolved role '+b['primary'])
        for r in [b['primary'],*b['supporting']]:
            for p in doc['components'][r]['pins']:
                if r in b['units'] and p['unit'] not in b['units'][r]:
                    continue
                assigned[r,p['unit'],p['pin']]+=1
                check(p['leaf'].split('/')[0]==b['id'],'leaf ownership')
                if p['net'] and not p['net'].startswith('unconnected-'):
                    ownership[p['net']].add(b['id'])
        check('_'.join(b['design_path'])==b['part_id'],'hierarchy key')
        for j in range(1,len(b['design_path'])+1):
            check(ROOT.joinpath('navigation',*b['design_path'][:j],'README.md').is_file(),'missing navigation')
        from ...examples.working import folder
        check((folder(b['part_id'])/'working.yaml').is_file(),'example missing')
    if doc.get('pixel_chains'):
        observed=set()
        for chain in doc['pixel_chains']:
            prev=None
            for pixel in chain['pixels']:
                ref=pixel['ref']
                check(ref not in observed,'duplicate pixel '+ref)
                observed.add(ref)
                pins={p['pin']:p for p in doc['components'][ref]['pins']}
                a=pins[pixel['input_pin']]
                b=pins[pixel['output_pin']]
                check(a['net']==pixel['input_net'] and b['net']==pixel['output_net'],'data endpoints')
                check(a['leaf'].split('/')[0]==pixel['block'],'pixel link')
                if prev is not None:
                    check(prev['output_net']==a['net'] and a['net'],'pixel order')
                    net=doc['routing']['aliases'].get(a['net'])
                    check(net and net in a['pcb_nets'] and net in prev['copper'],'pixel copper')
                prev=dict(pixel,copper=b['pcb_nets'])
    if row['wave']=='H':
        parts=doc['components']
        for signal in doc['signal_connections']:
            n=signal['net']
            terminal=signal['ref'],signal['pin']
            check(any(p['pin']==terminal[1] and p['net']==n for p in parts[terminal[0]]['pins']),'header membership')
            peers={(r,p['pin']) for r,c in parts.items() for p in c['pins'] if p['net']==n and r!=terminal[0]}
            observed={(p['ref'],p['pin']) for p in signal['peers']}
            for branch in signal['branches']:
                ref=branch['ref']
                check(parts[ref]['value']==branch['value'] and {n,branch['to']}=={p['net'] for p in parts[ref]['pins']},'branch')
                observed.update((ref,p['pin']) for p in parts[ref]['pins'] if p['net']==n)
            check(observed==peers,'signal peer set')
            mapped=doc['routing']['aliases'].get(n)
            length=doc['routing']['routes'].get(mapped,{}).get('length_mm')
            check(signal['pcb_net']==mapped and length==signal['segments_mm'],'signal measurement')
    if row['wave'] in 'IJKL':
        routes=doc['routing']['routes'].values()
        if any(len(t['terminals'])>1 for t in routes) and not any(t['segments'] or t['vias'] for t in routes):
            problems.append('Multiple contacts share a net without routed tracks or vias. Review copper geometry.')
    if row['wave']=='F':
        report=doc['power_evidence']
        for net,info in report['named'].items():
            items=[(ref,p['unit'],p['pin'],p['leaf']) for ref,c in doc['components'].items()
                   for p in c['pins'] if p['net']==net]
            check(items and items==[(p['ref'],p['unit'],p['number'],p['leaf']) for p in info['pins']],'rail pin mismatch')
            route=doc['routing']['routes'].get(info['pcb_net'])
            check(info['segments_mm']==(route['length_mm'] if route else None),'whole-net measurement')
        check(all(not part['terminals'] for part in report['copper_without_contacts'].values()),'contactless route')
    if assigned!=expected or any(n!=1 for n in assigned.values()):
        problems.append('terminal conservation')
    for b in doc['blocks']:
        ports={n:sorted(v-{b['id']}) for n,v in ownership.items() if b['id'] in v and len(v)>1}
        check(ports==b['ports'],'shared nets')
    for edge in doc['diagram_links']:
        for n in edge['nets']:
            check(set(edge['nodes'])<=ownership[n],'diagram endpoint')
    return dict(short=row['short'],source=row['source'],raw_multiterminal=len(groups(pcb)),
        export_multiterminal=len(groups(raw)),assigned=sum(assigned.values()),shared_nets=sum(len(v)>1 for v in ownership.values()),
        problems=problems,disagreements=diffs,**resolved,sha256=digest(path),seconds=round(time.monotonic()-start,3),checked=utc())


def main():
    rows,_,_=inventory()
    counts=Counter()
    for r in rows:
        if r['wave'] not in sys.argv and r['batch'] not in sys.argv and r['short'] not in sys.argv:
            continue
        dest=D/'audits'/(r['short']+'.json')
        source=base(r)/'analysis/functional_blocks.yaml'
        if not source.exists():
            counts['missing']+=1
            continue
        try:
            info=load(dest) if dest.exists() else {}
            if info.get('sha256')!=digest(source):
                info=audit(r)
                put(dest,info)
            counts.update(info['problems'] or ['passed'])
        except Exception as exc:
            print(r['short'],str(exc)[:140],flush=True)
            put(dest,dict(short=r['short'],problems=[str(exc)]))
            counts['error']+=1
    print(counts.most_common(15))


if __name__=='__main__':
    main()

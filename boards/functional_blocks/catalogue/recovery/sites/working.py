"""TinyFPGA's four JTAG sites share one schematic identity. Preserve every physical pad."""
from collections import Counter
from kicad_agents import sexpr as sx
from ...ledger.working import check,ROOT


def confirm(row,records,pads,routes,sch):
    pcb=sx.load(ROOT/'config/part_details'/row['project_id']/'original/working.kicad_pcb')
    sites=[fp for fp in sx.board_footprints(pcb) if sx.child(fp,'path') and sx.child(fp,'path')[1]=='/598412AC']
    th='Pin_Headers:Pin_Header_Straight_1x05_Pitch2.54mm'
    sm='TinyFPGA:Pin_Header_Straight_1x05_Pitch2.54mm_SMD'
    expected=Counter({th:3,sm:1})
    check(Counter(r['footprint'] for r in records)==Counter(fp[1] for fp in sites)==expected and
          all(r['value']=='JTAG' and r['status']=='unmatched' and r['reference']=='J2' for r in records),
          'JTAG site identities changed')
    symbol,=[s for s in sch['symbols'] if s['reference']=='J2']
    check(symbol['placements'][0]['stamp']=='598412ac' and symbol['footprint']==th,'JTAG sheet identity')
    nets={p['pin']:p['net'] for p in symbol['pins']}
    copper={str(i):('GND' if i==4 else 'Net-(J2-Pad'+str(i)+')') for i in range(1,6)}
    check(nets=={n:v.replace('-Pad','-P') for n,v in copper.items()} and Counter((p['number'],p['net']) for p in pads['J2'])==
          Counter({pair:4 for pair in copper.items()}),'JTAG contact mapping')
    for site in sites:
        check(Counter((p[1],sx.child(p,'net')[-1]) for p in sx.children(site,'pad'))==
              Counter(copper.items()),'JTAG site pads')
    singles={}
    for ref,n in [('J1','4'),('J3','6')]:
        pad,=[p for p in pads[ref] if p['number']==n]
        name=pad['net']
        net=routes[name]
        pin,=[p for s in sch['symbols'] if s['reference']==ref for p in s['pins'] if p['pin']==n]
        check(name=='Net-('+ref+'-Pad'+n+')' and pin['net'].startswith('unconnected-') and
              net['terminals']==[ref+'.'+n] and not any(net[z] for z in ('segments','vias','zones')),'singleton changed')
        singles[name]=pin['net']
    return dict(sites=records,reference='J2',schematic=th,stamp='598412ac',isolated=singles,
                note='Four JTAG footprint instances share five logical contacts. Actual connector population unknown.')

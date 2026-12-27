"""Pinless Eagle symbols with numbered, unconnected package lands. Preserve the original pads."""
from xml.etree import ElementTree as ET
from ..ledger.working import ROOT,check


LABELS={'8fa5ef':('8821','UNK8821'),'02bdc7':('TMF8821','TMF8821'),
        '5aad05':('8820','UNK8820'),'892714':('TMF8820','TMF8820')}


def inspect(row,bom,pads,parts):
    k=row['short']
    if k=='fd2db5':
        return prototype(row,bom,pads,parts)
    if k not in LABELS and k!='414fb5':
        return {},{}
    original=ROOT/'config/part_details'/row['project_id']/'original'
    brd=ET.parse(original/'working.brd')
    sch=ET.parse(original/'working.sch')
    ref,r=LABELS.get(k,('HS1','HS1'))
    if k in LABELS:
        library,ds,package,expected='SparkFun-Aesthetics','PROD_ID_NO-PASTE','PRODUCT_IDENT_NO_SILK',['1']
    else:
        library,ds,package,expected='SparkFun-Electromechanical','HEATSINK','HEATSINK_PRT-9576',['P$1','P$2']
    element=brd.find('.//board/elements/element[@name="'+ref+'"]')
    part=sch.find('.//parts/part[@name="'+ref+'"]')
    lib=sch.find('.//libraries/library[@name="'+library+'"]')
    device=lib.find('devicesets/deviceset[@name="'+ds+'"]/devices/device[@name="'+part.get('device')+'"]')
    pkg=brd.find('.//libraries/library[@name="'+library+'"]/packages/package[@name="'+package+'"]')
    check(part.get('library')==element.get('library')==library and part.get('deviceset')==ds and
          device.get('package')==element.get('package')==package and not device.findall('connects/connect') and
          not any(x.get('element')==ref for x in brd.iter('contactref')) and
          not any(x.get('part')==ref for x in sch.iter('pinref')) and r not in parts,'unexpected electrical binding')
    check(sorted(x.get('name') for x in list(pkg.findall('pad'))+list(pkg.findall('smd')))==expected
          and sorted(x['number'] for x in pads[r])==expected and not any(x['net'] for x in pads[r]) and
          bom[r]['footprint'].split(':')[-1]==package,'pinless footprint changed')
    if k in LABELS:
        check(pkg.find('smd').get('cream')=='no','label now has paste')
        return {r:dict(package=package,library=library,pads=pads[r],reference=ref,
            reason='Unconnected product identification mark without paste or device pins.')},{}
    check(all(p.get('drill')=='2.54' for p in pkg.findall('pad')),'mounting holes changed')
    return {},{r:dict(bom[r],reason='PRT-9576 heatsink with two 2.54 mm mounting holes and no electrical pin.')}

def prototype(row,bom,pads,parts):
    folder=ROOT/'config/part_details'/row['project_id']/'original'
    board=ET.parse(folder/'working.brd')
    schematic=ET.parse(folder/'working.sch')
    refs={e.get('name') for e in board.findall('.//board/elements/element')
          if e.get('library')=='Atmex' and e.get('package')=='3-STRIP'}
    instances={p.get('name') for p in schematic.findall('.//parts/part')
               if p.get('library')=='Atmex' and p.get('deviceset')=='3-STRIP' and p.get('device')==''}
    device=schematic.find('.//libraries/library[@name="Atmex"]/devicesets/deviceset[@name="3-STRIP"]/devices/device[@name=""]')
    check(len(refs)==20 and refs==instances and not refs.intersection(parts) and device.get('package')=='3-STRIP'
          and not device.findall('connects/connect'),'prototyping symbols changed')
    check(not any(x.get('element') in refs for x in board.iter('contactref')) and
          not any(x.get('part') in refs for x in schematic.iter('pinref')),'prototype now wired')
    pkg=board.find('.//libraries/library[@name="Atmex"]/packages/package[@name="3-STRIP"]')
    expected={'1':-2.54,'P$5':2.54,'P$6':0.0}
    check({p.get('name'):float(p.get('x')) for p in pkg.findall('pad')}==expected and
          all(p.get('drill')=='1.2' and float(p.get('y'))==0 for p in pkg.findall('pad')),
          'unexpected prototype pad pattern')
    for ref in refs:
        check(bom[ref]['footprint'].split(':')[-1]=='3-STRIP' and len(pads[ref])==3 and
              {p['number'] for p in pads[ref]}==expected.keys() and not any(p['net'] for p in pads[ref]),
              'prototype pad assignment changed')
    return {r:dict(package='3-STRIP',library='Atmex',pads=pads[r],
            reason='Prototyping lands without a device pin or assigned net. No continuity inferred.')
            for r in sorted(refs)},{}


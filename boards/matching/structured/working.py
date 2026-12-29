"""Decode structured passive labels only with corroborating symbol and pad evidence."""
from math import dist
import re

SIZES={
    '0402':('1005',0.75,1.20), '0603':('1608',1.15,1.95),
    '0805':('2012',1.50,2.45), '1206':('3216',2.45,3.65),
    '1210':('3225',2.45,3.65), '2010':('5025',4.0,5.8), '2220':('5650',4.4,6.3)
}


def resolve(index,fields,kind,size,pads,cross):
    from kicad_agents.oomp_matching_agent import resistance_taxonomy,capacitance_taxonomy
    if size not in SIZES or kind not in ('resistor','capacitor'):return
    val=fields['value']
    letter='R' if kind=='resistor' else 'C'
    if not val.startswith(letter+'_'):return
    metric,low,high=SIZES[size]
    if fields['footprint']!=f'antmicro-footprints:{letter}_{size}_{metric}Metric':return
    label=fields['library_id'].partition(':')
    if label[2]!=val or not label[0].startswith('antmicro'+kind.title()+'s'):return
    if len(pads)!=2 or {p.get('number') for p in pads}!={'1','2'} or any(p.get('type')!='smd' for p in pads):return
    try:
        a,b=[(p['local_position']['x'],p['local_position']['y']) for p in pads]
        if not low<=dist(a,b)<=high:return
    except (KeyError,TypeError,ValueError):
        return
    _,token,*attrs=val.split('_')
    if attrs.count(size)!=1:return
    attrs.remove(size)
    if letter=='R':
        if not re.fullmatch(r'\d+(?:[RkM]\d*)?',token):return
        if attrs and not all(re.fullmatch(r'\d+(?:\.\d+)?(?:%|A)',a) for a in attrs):return
        number=resistance_taxonomy(token)
        part=f'electronic_resistor_{size}_{number}_ohm'
    else:
        if not re.fullmatch(r'\d+[pnu]\d*',token):return
        if attrs and not all(re.fullmatch(r'\d+(?:\.\d+)?V|X[578][RL]|C0G',a) for a in attrs):return
        number=capacitance_taxonomy(token)
        part=f'electronic_capacitor_{size}_{number}'
    if not number or part not in index.by_id:return
    evidence='Manufacturer library label, package code, two SMD pads and nominal value agree.'
    if attrs or cross.get('disagree_count'):
        reason='Check the additional ratings '+', '.join(attrs)+'.' if attrs else 'Review the reported pin or net disagreement.'
        return dict(status='unmatched',accepted=False,proposed_oomp_id=part,
                    candidates=[dict(oomp_id=part,score=0.8,reasons=[evidence,reason])],reasons=[reason])
    return dict(status='matched',accepted=True,confidence=1.0,identity_scope='generic_family',
                oomp_id=part,proposed_oomp_id=part,reasons=[evidence,'Retain the original MPN for purchasing.'])


# MPN as the value. Normalize bottom-side Y before checking the ordered pad centres.
# EC15 numbering is rotated relative to the OOMP footprint. Keep the source copper.
ORDER_CODES={
    'SK6805-EC15':('electronic_led_1515_rgb_sk6805_opsco_sk6805_ec15',
        'launch:SK6805-EC15','launch:LED_SK6805-EC15',('','OPSCO','Guangdong OPSCO Technology'),
        ('DIN','VDD','DOUT','VSS'),((-.475,-.475),(-.475,.475),(.475,.475),(.475,-.475)),(.55,.55)),
    'BAV70,215':('electronic_diode_switching_dual_common_cathode_sot_23_nexperia_bav70_215',
        'Device:D_Dual_CommonCathode_AAK','Package_TO_SOT_SMD:SOT-23',('Nexperia',),
        ('A','A','K'),((-1,-.95),(-1,.95),(1,0)),(.90,.80)),
    'USBLC6-2SC6':('electronic_diode_esd_array_sot_23_6_stmicroelectronics_usblc6_2sc6',
        'Power_Protection:USBLC6-2SC6','Package_TO_SOT_SMD:SOT-23-6',('ST','STMicroelectronics'),
        ('I/O1','GND','I/O2','I/O2','VBUS','I/O1'),
        ((-1.1,-.95),(-1.1,0),(-1.1,.95),(1.1,.95),(1.1,0),(1.1,-.95)),(1.06,.65)),
}


def exact_order(index,fields,component):
    code=fields['value']
    if code not in ORDER_CODES:return
    part,symbol,fp,makers,names,centres,dimensions=ORDER_CODES[code]
    pcb=component.get('pcb') or {}
    units=(component.get('schematic') or {}).get('units') or []
    if (part not in index.by_id or fields.get('manufacturer') not in makers or fields.get('mpn') not in ('',code)
        or fields['library_id']!=symbol or fields['footprint']!=fp or len(units)!=1
        or pcb.get('library_id')!=fp or pcb.get('value')!=code or pcb.get('layer') not in ('F.Cu','B.Cu')):
        return
    unit=units[0]
    props=unit.get('properties') or {}
    if any(props.get(k) for k in ('LCSC','LCSC Part #','LCSC Part','LCSC Part Number','JLCPCB Part #')):return
    pads=pcb.get('pads') or []
    pins=unit.get('pins') or []
    if len(pads)!=len(names) or len(pins)!=len(names):return
    expected={str(i):name for i,name in enumerate(names,1)}
    if ({p.get('number'):p.get('name') for p in pins}!=expected
            or {p.get('number'):p.get('pin_function') for p in pads}!=expected):return
    sign=1 if pcb['layer']=='F.Cu' else -1
    for p in pads:
        if p.get('type')!='smd':return
        try:
            xy=p['local_position']
            wh=p['size']
            if not (dist((xy['x'],sign*xy['y']),centres[int(p['number'])-1])<.001
                    and dist((wh['x'],wh['y']),dimensions)<.001):return
        except (TypeError,KeyError,ValueError):return
    evidence='Exact order code in value, source symbol and PCB pad geometry and pin functions agree. Preserve original lands.'
    cross=component.get('connectivity_cross_check') or {}
    if not cross.get('available') or cross.get('disagree_count')!=0:
        reason='Confirm the sheet instance and net names against the KiCad export before accepting.'
        return dict(status='unmatched',accepted=False,proposed_oomp_id=part,
                    candidates=[dict(oomp_id=part,score=.85,reasons=[evidence,reason])],reasons=[reason])
    return dict(status='matched',accepted=True,confidence=1.0,identity_scope='exact_mpn',
                oomp_id=part,proposed_oomp_id=part,reasons=[evidence])

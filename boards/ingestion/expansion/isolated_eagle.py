"""Verify Eagle's anonymous single-pin signals against the original device and copper."""
import re
from xml.etree import ElementTree as ET


def one(rows,**fields):
    found=[x for x in rows if all(x.get(k)==v for k,v in fields.items())]
    return found[0] if len(found)==1 else None


def original_pair(source):
    return ET.parse(source/'working.sch'),ET.parse(source/'working.brd')


def evidence(pair,pin,ref,net,features,solitary):
    sheet,pcb=pair
    pad=pin['pin']
    label=pin.get('name')
    if not label or not re.fullmatch(r'N\$\d+',net) or solitary.get(net)!=(ref,pad):return
    if pin['net'] not in (f'unconnected-({ref}-Pad{pad})',f'unconnected-({ref}-{label}-Pad{pad})'):return
    if len(features)!=1:return
    item=features[0]
    if (item.get('kind'),item.get('reference'),item.get('number'))!=('pad',ref,pad):return
    signal=one(pcb.findall('./drawing/board/signals/signal'),name=net)
    if signal is None or len(signal)!=1 or signal[0].tag!='contactref':return
    if (signal[0].get('element'),signal[0].get('pad'))!=(ref,pad):return
    board_contacts=pcb.findall('./drawing/board/signals/signal/contactref')
    if one(board_contacts,element=ref,pad=pad) is None:return
    raw=one(sheet.findall('./drawing/schematic/sheets/sheet/nets/net'),name=net)
    if raw is None or len(raw)!=1 or raw[0].tag!='segment':return
    if any(x.tag not in ('pinref','wire') for x in raw[0]):return
    contacts=raw.findall('./segment/pinref')
    if len(contacts)!=1 or contacts[0].get('part')!=ref or contacts[0].get('pin')!=label:return
    gate=contacts[0].get('gate')
    if not gate or one(sheet.iter('pinref'),part=ref,gate=gate,pin=label) is None:return
    part=one(sheet.findall('./drawing/schematic/parts/part'),name=ref)
    element=one(pcb.findall('./drawing/board/elements/element'),name=ref)
    if part is None or element is None or part.get('library')!=element.get('library'):return
    library=one(sheet.findall('./drawing/schematic/libraries/library'),name=part.get('library'))
    if library is None:return
    family=one(library.findall('./devicesets/deviceset'),name=part.get('deviceset'))
    if family is None:return
    device=one(family.findall('./devices/device'),name=part.get('device'))
    if device is None or not device.get('package') or device.get('package')!=element.get('package'):return
    connections=device.findall('./connects/connect')
    mapping=one(connections,gate=gate,pin=label)
    if mapping is None or mapping.get('pad')!=pad:return
    if sum(pad in c.get('pad','').split() for c in connections)!=1:return
    return dict(reference=ref,pin=pad,gate=gate,name=label,package=device.get('package'),
                schematic=pin['net'],source_signal=net,
                evidence='One Eagle pin, one device pad, no other contacts or routes in either PCB. KiCad exported an isolated terminal.')


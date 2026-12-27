"""Original Eagle power pins without a pinref. Require explicit device, pin name and PCB evidence."""
from collections import defaultdict
from xml.etree import ElementTree as ET
from ..ledger.working import check

SHELL={'9df1fd':'X1','6f4016':'X1','00ebb6':'X2','4e1154':'X1','b078c7':'X2','e1d9e5':'X2'}
CHIP={'2ba6f5':{'VCC'},'2ed476':{'VBUS'},'d4e9a3':{'DCC','DEC2'},'27a5af':{'DCC','DEC2'},'3b9910':{'DCC'},'764437':{'DCC'},'c0bf4b':{'NC1'}}
CASES={**SHELL,**{k:'U1' for k in CHIP},'2ba6f5':'IC1','2ed476':'U3'}


def expand(path,short,pcb,sch):
    if short not in CASES and short not in EXTRA:
        return []
    src=ET.parse(path/'working.sch')
    refs=EXTRA.get(short) or {CASES[short]:{'GND@'+str(i) for i in range(1,5)} if short in SHELL else CHIP[short]}
    return [item for ref,names in refs.items() for item in expand_ref(short,src,ref,names,pcb,sch)]


EXTRA={'b6d224':{'X1':{'GND'}},'6cb89c':{'IC2':{'GND'}},'2b4cf7':{'CB1':{'VSYS'},'TFT1':{'GND'}},
       '47254b':{'U1':{'DCC','DEC2'}},'cfb632':{'U1':{'DCC','DEC2'}},'df88bd':{'U1':{'DCC','DEC2'}},
       '44a005':{'U$1':{'AGND'}},'5c9f01':{'U$1':{'VBAT','AGND','VUSB'}},'4f26bd':{'IC2':{'VSW'}}}


EXTRA.update({'089c8d':{'IC3':{'GND','VCC'}},'c5c867':{'TFT1':{'GND'}},
    **{k:{'LCD1':{'VBREF'}} for k in ('b5eb6b','e519ca','346bad')},
    **{k:{r:{'GND','VCC'} for r in ('IC2','IC3')} for k in
       ('42048c','f37081','9f757f','aa4a21','e2a1e0','260c02')}})


SOURCE_REF={('5e9daf','ARD0'):'ARD'}


def expand_ref(short,src,ref,expected,pcb,sch):
    raw=SOURCE_REF.get((short,ref),ref)
    if raw!=ref:
        check(not any(p.get('name')==ref for p in src.findall('.//parts/part')),'ambiguous original reference')
    part=src.find('.//parts/part[@name="'+raw+'"]')
    lib=src.find('.//libraries/library[@name="'+part.attrib['library']+'"]')
    ds=lib.find('./devicesets/deviceset[@name="'+part.attrib['deviceset']+'"]')
    device=ds.find('./devices/device[@name="'+part.attrib['device']+'"]')
    explicit={(p.get('gate'),p.get('pin')) for p in src.iter('pinref') if p.get('part')==raw}
    entries=[]
    for conn in device.findall('connects/connect'):
        gate=conn.get('gate')
        name=conn.get('pin')
        if name not in expected:
            continue
        g=ds.find('./gates/gate[@name="'+gate+'"]')
        if short in SHELL:
            check(gate=='SHELL' and g.get('addlevel')=='request','unexpected shell gate')
        sym=lib.find('./symbols/symbol[@name="'+g.attrib['symbol']+'"]')
        pin=sym.find('./pin[@name="'+name+'"]')
        check(pin.get('direction')=='pwr' and (gate,name) not in explicit,'implicit power direction')
        net=name.split('@')[0]
        if short=='42048c' and name=='VCC':
            nets=src.findall('.//sheet/nets/net')
            supplies={n.get('name') for n in nets if any(p.get('pin')=='VCC' for p in n.iter('pinref'))}
            references={(p.get('part'),p.get('gate')) for n in nets if n.get('name')=='+3V'
                        for p in n.iter('pinref') if p.get('pin')=='VCC'}
            check(gate=='P' and ref in ('IC2','IC3') and conn.get('pad')=='20'
                  and supplies=={'+3V'} and not any(n.get('name')=='VCC' for n in nets)
                  and references=={('P+'+str(i),'VCC') for i in range(1,13)}|{('IC4','G$1')},
                  'unexpected display VCC alias')
            net='+3V'
        for pad in conn.attrib['pad'].split():
            pair=ref,pad
            check(pair in pcb.get(net,set()) and not any(pair in group for group in sch.values()),'power contact conflict')
            entries.append(dict(ref=ref,gate=gate,pin=name,pad=pad,net=net,direction='pwr'))
            sch[net].add(pair)
    check({item['pin'] for item in entries}==expected,'incomplete power evidence')
    return entries

EXTRA.update({
    'f5aa88':{'IC1': {'VCC'}},
    'c6327b':{'J1': {'VIN', 'VUSB', 'VBAT'}},
    'c601ee':{'J1': {'VIN', '5V', 'D-', '3.3V_1', 'VBAT', '3.3V_2', 'D+'}},
    '945ab4':{'IC1': {'VCC', 'GND'}, 'IC3': {'VCC', 'GND'}, 'U$2': {'VIN', '3V'}},
    'f00edd':{'LCD1': {'VBREF'}},
    '39d4fe':{'LCD1': {'VBREF'}},
    '578811':{'U$17': {'VIN', '3V'}},
    'f142cf':{'U$17': {'VIN', '3V'}},
    'c12fa0':{'U1': {'VIN'}},
    '9e2667':{'U1': {'VIN'}},
    'c0379f':{'U1': {'DEC2', 'DCC'}},
    '9c7a1f':{'IC1': {'VCC', 'GND'}, 'IC2': {'VCC', 'GND'}},
    'c3a957':{'IC1': {'VCC', 'GND'}, 'IC2': {'VCC', 'GND'}},
    '3cfcf5':{'USB3': {'SHIELD'}, 'USB5': {'SHIELD'}},
    'a69ce1':{'U2': {'VIN', '3V'}},
    '7705ad':{'U1': {'DEC2', 'DCC'}},
    'd4d705':{'MS1': {'GND'}},
})

SHELL.update({'4f78bc': 'X1', '84953d': 'X1', 'fb127e': 'X1', '4cf6f1': 'X2'})
CASES.update(SHELL)


EXTRA.update({
    'fbdae9':{'U1': {'3V', 'VIN'}},
    'ae0c58':{'U1': {'VBUS'}},
    '5e9daf':{'ARD0': {'3V', 'VIN'}},
    'baccbe':{'X1': {'GND'}},
    '8b2f51':{'U1': {'VBUS'}},
})


EXTRA.update({
    '3a104c':{'U4': {'3V3OUT(50MA)'}},
})


EXTRA.update({
    '0a0dcc':{'J1': {'5V@4'}},
    'c6fe3e':{'J6': {'5V'}},
    'a8b1af':{'U1': {'VBUS'}},
    '10b229':{'U3': {'VBUS'}},
    'f40de6':{'U3': {'VCHG'}},
    '0577e4':{'X1': {'GND'}},
})

SHELL.update({'1eab69': 'X7'})
CASES.update(SHELL)


EXTRA.update({
    '726526':{'IC4': {'VSW'}},
    'c3fda1':{'J6': {'VPP'}, 'U1': {'VIO'}},
    'c32ede':{'IC3': {'VSW'}},
})

"""Bus Pirate accessory groupings, limited to the pinned rank and evidenced references."""
from .classify import recommend
from collections import Counter
import re

def profile(v,doc):
    rank=v['rank']
    parts=doc['components']
    path,signal=recommend(v,doc)
    if not path:raise ValueError('Missing expected CAD signal')
    nodes=[]
    nested={}
    def add(path,title,refs,detail,children=()):
        group=refs.split() if isinstance(refs,str) else refs
        if not group:return
        nodes.append([path,title,group,detail])
        items=[]
        for key,label,members in children:
            items.append(dict(module=key,label=label,refs=members.split(),note=label+'. Confirm fitted options against the board.'))
        if items:nested['B'+str(len(nodes))]=items
    def remaining():
        return sorted(parts.keys()-{r for n in nodes for r in n[2]})
    def nets(ref):
        return {p['net'] for p in parts[ref]['pins'] if p['net'] and not p['net'].startswith('unconnected-')}
    def headers():
        refs=sorted(r for r,c in parts.items() if c['value']=='Conn_01x10')
        if not refs:raise ValueError('Check host interface')
        for r in refs:
            if len(parts[r]['pins'])!=10:raise ValueError('Expected ten contacts')
        add('connector/header/gpio','Host interface',refs,'Ten positions carry supply, return and signal connections. Read the individual net labels for pin functions.')
    check='Check connector orientation, voltage levels and fitted options before reuse.'
    if rank==9:
        note='U1 bridges SDA and SCL to the two DDR5 sockets. The return path of the J1 shield requires review.'
        check='The schematic connects J1.SH to ground. The layout has S1 through S3 but no SH. The J4 shield lands are grounded. No substitute pad was inferred.'
        headers()
        add('connector/memory/ddr5','DDR5 sockets','J1 J4','J1 and J4 share HSDA, HSCL, PWR_GOOD and the supply rails.')
        add('level_translation/integrated','I²C translation','U1 C6 C7','TXS0102 joins SCL and SDA to HSCL and HSDA.',
             [('bypass','Dual rail bypass','C6 C7')])
        add('power_supply/linear_regulator','3.3 V regulator','U2 C4 C5 R9','ME6206 supplies +3.3V from BULK_VIN. R9 is a 1 kΩ rail load.',
             [('bypass','Input and output capacitors','C4 C5')])
        add('indicator/status/power','3.3 V indicator','D2 R2','R2 feeds D2 from +3.3V.')
        add('analog/transistor','Power-good interface','Q5 Q6 R8 R10 R11 R13 D3 R12','Q5 senses PWR_GOOD and drives Q6. R13 pulls PWR_GOOD_OUT up to BULK_VIN.',
             [('voltage_divider','Q5 emitter bias','R10 R11'),('status_led','Power-good indicator','D3 R12')])
    elif rank in (10,15,18):
        headers()
        note='Two switches select chip power and return. The serial bus reaches the socket directly.'
        add('configuration/switch','Chip supply selection','SW1 SW2','SW1 selects VCC_PIN or VOUT for VCC_CHIP. SW2 selects GND or GND_PIN for GND_CHIP.')
        add('indicator/status/power','VOUT indicator','D1 R1','R1 limits current from VOUT through D1 to ground.')
        package={10:'DIP',15:'SOP',18:'WSON'}[rank]
        refs={10:'J3 C1',15:'J3 J5 C1 C2',18:'U1 U2 C1 C2'}[rank]
        add('connector/test_socket/'+package.lower(),package+' socket interface',refs,
            'CS, SCLK, CDI and CDO go to the test positions. Capacitors bridge the selected chip rails.',
            [('bypass','Socket bypass','C1' if rank==10 else 'C1 C2')])
        if rank!=18 and 'WP' not in nets('J3'):
            check='WP appears at the host headers. J3 has HOLD on multiple contacts. Check the socket pinout against the intended memory before use.'
        if rank==18:check='U1 and U2 are marked 25LCxxx in the schematic but use WSON socket footprints. Verify socket population separately.'
    elif rank in (12,13):
        variant='KF141R' if rank==12 else 'KF141V'
        if nets('J1')!=nets('J2') or len(nets('J1'))!=10:raise ValueError('Review terminal pairing')
        if variant.lower() not in parts['J2']['footprint'].lower():raise ValueError('Terminal variant mismatch')
        note='Ten distinct nets connect a single-row host socket to the '+variant+' terminal block. The source does not assign signal functions.'
        add('connector/header','Host socket','J1','Ten positions on a 2.54 mm pitch. Preserve the numbered nets.')
        add('connector/terminal_block',variant+' terminal','J2','The two physical pads at each terminal carry one net.')
    elif rank==14:
        headers()
        note='Six- and eight-contact SIM sockets share card signals with the full-size socket.'
        add('configuration/switch','Card supply selection','SW1 SW2','SW1 selects the card supply. SW2 selects its return.')
        add('indicator/status/power','VOUT indicator','D2 R2','D2 returns to ground through the LED circuit fed by R2.')
        add('connector/smart_card','Card socket','J1 D1 R1','J1 brings out clock, reset, card I/O and the extra contacts. Its switch returns D1.',
            [('contact_indicator','Socket switch indication','D1 R1')])
        add('connector/sim','SIM sockets','U1 U2 U3','U2 exposes the extra C4 and C8 contacts. U1 and U3 are six-contact alternatives.')
    elif rank==11:
        headers()
        note='Four infrared receivers return separate signals. IO4 drives the transmitter through U5 and Q3.'
        add('indicator/status/power','VOUT indicator','D1 R10','R10 limits current through D1.')
        for channel,refs in [('IO1','U1 R8 C4 R9'),('IO3','U2 R1 C1 R2'),('IO5','U3 R4 C2 R5'),('IO7','U4 R7 C5 R12')]:
            u,r,c,bias=refs.split()
            if channel not in nets(u):raise ValueError('Receiver channel disagreement')
            add('sensor/optical/infrared',parts[u]['value'],refs,'Receiver output on '+channel+' with local supply filtering and output bias.',
                [('filter','Receiver supply filter',r+' '+c)])
        add('communication/infrared/transmitter','IR transmitter','Q3 D3 D4 U5 R3 D9 D10 J3 R6 R11 R13 C3 C6 C7 C8',
            'Q3 drives D3 and D4 in series. The links on J3 select the emitter return resistance.',
            [('selection','Emitter resistance options','J3 R6 R11 R13'),('buffer','Drive and bias','U5 R3 D9 D10'),('emitter','Series IR LEDs','D3 D4'),('supply','Shared VOUT bypass','C3 C6 C7 C8')])
    elif rank==17:
        headers()
        note='The host supplies PWM to a discrete boost circuit. The board exposes both VPP and a separately switched VPP output.'
        add('indicator/status/power','Input indicator','D1 R1','R1 and D1 are connected across VOUT and ground.')
        add('power_supply/switching_converter/boost','VPP boost','Q4 L1 D2 D3 C13 C14 C15',
            'Q4 switches the L1 junction under VPP_PWM control. D2 feeds the VPP reservoir.',
            [('input_filter','Input bypass','C13 C14'),('output_filter','Reservoir and clamp','C15 D3')])
        add('analog/voltage_divider','VPP feedback','R22 R24 D4','R22 and R24 divide VPP for VPP_ADC. D4 shunts the sense node to ground.')
        add('power_supply/load_switch','VPP output control','Q1 Q2 Q3 R23 R25 R27 R28 R29',
            'VPP_HIGH operates Q3 and Q1. VPP_LOW operates Q2 through R29.',
            [('high_side','High side drive','Q1 Q3 R23 R25 R27'),('discharge','Low side path','Q2 R28 R29')])
        add('connector/header/gpio','Target header','J4','Eight positions expose VPP, VPP_SW, VOUT, ground and IO4 through IO7.')
    else:
        raise ValueError('No reviewed accessory grouping for '+str(rank))
    if remaining() or Counter(r for n in nodes for r in n[2])!=Counter(parts.keys()):
        raise ValueError('Review accessory members '+str(remaining()))
    edges=[]
    for i,node in enumerate(nodes):
        left=set().union(*(nets(r) for r in node[2]))
        for j,right in enumerate(nodes[:i]):
            common=sorted(left.intersection(set().union(*(nets(r) for r in right[2])))-{'GND'})
            if common:edges.append([j,i,common[0] if len(common)==1 else 'Shared nets',*common])
    return dict(title=v['project'],family=path.replace('/','_'),pattern=['board_pattern',*path.split('/')],
        note=note,check=check,nodes=nodes,nested=nested,edges=edges)

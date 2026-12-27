"""Describe what a physical header exposes, independently of its vendor and package."""
import re
from ..ledger.working import HERE,read
OVERRIDES=read(HERE/'headers/overrides.yaml') if (HERE/'headers/overrides.yaml').exists() else {}
USES={
    'i2c':'Connect a controller to the clock and data pair',
    'spi':'Access the synchronous serial bus',
    'uart':'Connect serial transmit and receive lines',
    'isp':'Program the controller through the serial programming interface',
    'swd':'Connect a debugger to clock and data',
    'jtag':'Access the debug and test chain',
    'gpio':'Connect external digital inputs or outputs',
    'analog':'Measure or supply an analog signal',
    'power_input':'Feed the input rail',
    'power_output':'Access the output rail',
    'power_return':'Connect the common return',
    'supply_control':'Connect supply rails and control signals',
    'battery':'Access the battery connections',
    'control':'Use the control or status pins',
    'clock':'Access the timing signal',
    'fanout':'Adapt between contact patterns',
    'led_data':'Connect the LED data path',
    'touch':'Access the touch panel electrodes',
    'one_wire':'Access the 1-Wire data line',
    'can':'Connect the CAN differential pair',
    'usb':'Access the USB data pair',
}
from collections import defaultdict,Counter
from ..intake.working import connected
from ..rails.working import label

FORMS=re.compile(r'(?:\bHEADER|PINHD|PINHEADER|CONN_0\d|HEADER_|_HEADER_|^M0\d(?:SIP|PTH)|^1X\d+[_-]?(ROUND|LONG|LOCK)?$)')
EXCLUDE=re.compile('SCREWTERM|TERMINAL|SOLDERJUMP|CASTEL|USB_|RJ45|JST|QWIIC|FPC|IDC_SOCKET|POKEHOME|DE9|TEST.POINT|TP_PAD|PAD[.]')
TITLES={
 'i2c':'I²C access','spi':'SPI access','uart':'UART serial','swd':'SWD debug',
 'jtag':'JTAG debug','isp':'In-system programming','usb':'USB data','can':'CAN bus',
 'rs485':'RS-485 bus','i2s':'I²S audio','clock':'Clock output','analog':'Analog signals',
 'power':'Power rails','supply_control':'Power and control','battery':'Battery access',
 'gpio':'Digital I/O','control':'Control and status','motor':'Motor windings',
 'led_data':'LED data','audio':'Audio signals','display':'Display signals',
 'power_input':'Supply input','power_output':'Supply output','fanout':'Pin adapter',
 'prototype_strip':'Common prototyping strip','single_signal':'Signal access','differential':'Differential pair',
 'contacts':'Switch contacts','button':'Button input','encoder':'Encoder signals','open':'Unassigned lands',
 'one_wire':'1-Wire data','led_output':'LED output','usb_control':'USB bridge control',
 'updi':'UPDI programming','antenna':'Antenna feed','touch':'Touch panel contacts','power_return':'Ground access',
 'level_shift':'Level translation','parallel':'Parallel data','sd_card':'Memory card','rs232':'RS-232 serial',
 'device':'Device breakout','test':'Test signals','unresolved':'Unresolved purpose'}
GENERIC={'connector/header','connector/contact','connector/pad_row'}
BUS={'i2c','spi','uart','swd','jtag','isp','usb','can','rs485','i2s'}


HOST_HEADERS={'connector/arduino','connector/feather','connector/host/raspberry_pi',
              'connector/host/esp32','connector/host/photon','connector/beaglebone',
              'connector/picowbell','connector/mikrobus','connector/xbee','connector/uart'}


def physical(b,c,r,reviewed=False):
    path=b['category_path']
    fp=str(c.get('footprint') or '').split(':')[-1].upper()
    v=str(c.get('value') or '').upper()
    if 'I2C_STANDARDJS' in str(c.get('symbol','')).upper() or 'I2C_STANDARDJS' in v:
        return False
    if reviewed and path.startswith('connector/i2c/') and fp=='1X10_SMD_COMBINED':
        # One mixed-signal header shares SDA and SCL with the Qwiic socket.
        pins={p['pin']:p['net'] for p in c['pins']}
        pads={p['number']:re.sub(r'^~[{]([^{}]+)[}]$',r'~\1',p['net'] or '') for p in c['pads']}
        if len(c['pins'])==len(c['pads'])==10:
            return (pins==pads and set(pins)=={str(n) for n in range(1,11)}
                    and all(connected(net) for net in pins.values()))
        return (len(pads)==len(c['pads'])==len(c['pins'])==20 and pads==pins
                and all((connected(pins.get(f'{n}A')) or (n==3 and pins.get('3A')==''))
                        and pins[f'{n}A']==pins.get(f'{n}B')
                        for n in range(1,11)))
    if reviewed and path=='programming/isp' and fp=='2X03' and v=='ICSP':
        pins={p['pin']:p['net'] for p in c['pins']}
        pads={p['number']:p['net'] for p in c['pads']}
        required={'1':'MISO','3':'SCK','4':'MOSI','5':'RST','6':'GND'}
        return (len(pins)==len(c['pins'])==len(c['pads'])==6
                and pins.keys()==pads.keys()==required.keys()|{'2'}
                and all(pins[n]==pads[n]==net for n,net in required.items())
                and not connected(pins['2']) and not connected(pads['2']))
    if reviewed and path.startswith('connector/header') and fp=='1X07_CASTEL':
        pads={p['number']:p['net'] for p in c['pads']}
        pins={p['pin']:p['net'] for p in c['pins']}
        return (len(pads)==len(c['pads'])==len(c['pins'])==14 and pads==pins
                and all(str(n) in pads and str(n)+'C' in pads
                        and connected(pads[str(n)]) and pads[str(n)]==pads[str(n)+'C'] for n in range(1,8)))
    # A reviewed digital row can be labelled like a range of diodes.
    row=re.fullmatch(r'D(\d+)-(\d+)',r)
    if reviewed and row and path.startswith('connector/header') and re.fullmatch(r'1X0?\d+-CLEANBIG',fp):
        count=int(row[2])-int(row[1])+1
        if count==int(fp.split('-')[0][2:]) and count==len(c['pads']) and count>1:
            if {str(p['number']) for p in c['pads']}=={str(n+1) for n in range(count)}:
                return True
    # A named test row is still a physical header. Single probe pads stay test-only.
    test_row=re.fullmatch(r'1X0?(\d+)_NO_SILK',fp)
    if reviewed and re.fullmatch(r'TP\d+',r) and path=='test/contact' and test_row:
        count=int(test_row[1])
        if count>1 and count==len(c['pads']) and count==len(c['pins']):
            return {str(p['number']) for p in c['pads']}=={str(n+1) for n in range(count)}=={str(p['pin']) for p in c['pins']}
    if r.startswith(('TP','FID')) or re.match(r'^(?:R|D|C|L|Q|LED)\d',r):
        return False
    if path in ('connector/electrical_standoff','connector/castellated') or fp.startswith('SMTSO-'):
        return False
    if EXCLUDE.search(fp) or path.startswith(('connector/terminal','connector/usb','connector/package_','connector/fpc','connector/flex','test/')):
        return False
    if reviewed and fp not in {'MICRO_BIT-RA_SMD','M.2-CONNECTOR-E'}:
        if path in HOST_HEADERS:
            return True
        if path=='connector/contact' and fp in {'1X10_SMD_MALE','1X12_SMD_COMBINED','2X3_SMD','FTDI_BASIC'}:
            return True
        if path=='programming/debug_port' and fp in {'2X5-PTH-1.27MM','2X3-NS','2X3','2X03',
                'PIN_HEADER_STRAIGHT_1X05_PITCH2.54MM','PIN_HEADER_STRAIGHT_1X06_PITCH2.54MM'}:
            return True
    if b['primary']!=r and not (FORMS.search(fp) or FORMS.search(v) or 'connector_header_' in (c.get('oomp_id') or '')):
        return False
    if path=='configuration/mode' and re.fullmatch(r'PINHD-2X4',v) and fp=='2X04' and len(c['pads'])==8:
        return True
    if path.startswith('connector/header'):
        return True
    return bool('connector_header_' in (c.get('oomp_id') or '') or
                (path.startswith('connector/') and (FORMS.search(fp) or FORMS.search(v))))


def aliases(name):
    name=str(name or '').upper().replace('~{','').replace('}','')
    if name.startswith(('NET-(','N$','UNCONNECTED-')):
        return set()
    words={name.lstrip('/')}
    words.update(re.findall(r'[A-Z][A-Z0-9]*[+-]?',name))
    if name in ('RX-I','TX-O'):
        words.add(name[:2])
    for item in tuple(words):
        t=re.fullmatch(r'(SDA|SCL|MOSI|SCK|SCLK|MISO|TXD?|RXD?|SWCLK|SWDIO)\d+',item)
        if t: words.add(t[1])
    return words


def purposes(signals,power,peers,unidentified,pattern):
    """Require complementary signals. Single TX, SDA or GPIO alternate functions do not establish a bus."""
    s=set(signals)
    results=[]
    def has(*keys):
        return bool(s.intersection(keys))
    if has('SDA','SDX') and has('SCL','SCX'):
        results.append('i2c')
    if (has('SCK','SCLK','SPICLK') or (has('CLK','CK') and has('MOSI','MISO'))) and has('MISO','MOSI','SDI','SDO','CIPO','COPI','DOUT','DIN','SD0','SD1'):
        results.append('spi')
    if has('RX','RXD','RXI','RXIN') and has('TX','TXD','TXO','TXOUT'):
        results.append('uart')
    if has('SWDIO') and has('SWCLK','SWDCLK'):
        results.append('swd')
    if {'TCK','TMS','TDI','TDO'}<=s:
        results.append('jtag')
    if 'spi' in results and has('RESET','RST','NRST') and has('MISO','CIPO') and has('MOSI','COPI') and has('ICSP','ISP','AVRISP'):
        results.insert(0,'isp')
    if has('D+','USBDP','USB+','USB_DP') and has('D-','USBDM','USB-','USB_DM'):
        results.append('usb')
    if has('CANH','CAN_H') and has('CANL','CAN_L'):
        results.append('can')
    if (has('RS485A','RS485_A') and has('RS485B','RS485_B')) or ('rs485' in pattern and {'A','B'}<=s):
        results.append('rs485')
    if has('BCLK','BCK') and has('LRCLK','WS','LRCK'):
        results.append('i2s')
    if has('UPDI'):
        results.append('updi')
    if any(re.fullmatch(r'OW\d+|1WIRE',t) for t in s):
        results.append('one_wire')
    if results:
        return results
    if has('NEOIN','NEOOUT','NEO_IN','NEO_OUT','PIXELIN','PIXELOUT') or (('lighting' in pattern or 'led' in pattern) and has('DIN','DOUT','DATA','DI','DO')):
        results.append('led_data')
    if has('32KHZ','SQW','CLKOUT','CLKOUT1','1PPS','PPS'):
        results.append('clock')
    if has('AOUT','AIN','XOUT','YOUT','ZOUT','POT','VOUTA','VOUTB','DAC','ADC','ANALOG','AO','VREF') or any(re.fullmatch('(ADC|AIN|AOUT|DAC)[0-9]+',t) for t in s):
        results.append('analog')
    if has('SPK+','SPK-','LINEOUT','AUDIO','LOUT','ROUT','MIC+','MIC-'):
        results.append('audio')
    if has('MOTOR+','MOTOR-','AOUT1','BOUT1') and ('motor' in pattern or has('MOTOR+','MOTOR-')):
        results.append('motor')
    if any(re.fullmatch('G?PIO[0-9]+|IO[0-9]+|P[A-H]?[0-9]+|D[0-9]+',t) for t in s):
        results.append('gpio')
    if results:
        return results
    if has('ENC_A','ENC_B'):
        return ['encoder']
    if {'NO','NC'}<=s and has('COM','C'):
        return ['contacts']
    if has('A+','B+','IN+') and has('A-','B-','IN-'):
        return ['differential']
    if any(t.startswith('CBUS') for t in s):
        return ['usb_control']
    if not unidentified and power and not s:
        if power<={'GND','AGND','PGND','VSS','0V'}:
            return ['power_return']
        if any('BAT' in t or 'LIPO' in t for t in power):
            return ['battery']
        into=bool(power&{'VIN','V_IN','VBUS','VUSB'})
        out=bool(power&{'VOUT','V_OUT'})
        if into!=out and not power-{'VIN','V_IN','VBUS','VUSB','VOUT','V_OUT','GND','AGND','PGND','VSS','0V'}:
            return ['power_input' if into else 'power_output']
        return ['power']
    if has('EN','ENABLE','SHDN','RST','NRST','RESET','STAT','INT','INT1','INT2','IRQ','PG','PGOOD','ALERT','ALRT','LBO','SYSOFF','CONTROL','MFIO','OE','SELECT','WAKE','SHDN'):
        return ['supply_control' if power-{'GND','VSS','0V'} and ('power' in pattern or 'battery' in pattern) else 'control']
    if 'connector/touchscreen' in peers:
        return ['touch']
    if peers and all(v.startswith('connector/') for v in peers) and ('adapter' in pattern or
            any(v.startswith(('connector/fpc','connector/package','connector/flex')) for v in peers)):
        return ['fanout']
    if any(v.startswith(('sensor/','controller/','input/','clock/','communication/','memory/','display/','connector/touchscreen','drive/')) for v in peers):
        return ['device']
    if has('SIGNAL','TEMP_DAT','SOIL_DAT','OUT','DATA','IN'):
        return ['single_signal']
    return ['unresolved']


def describe(d):
    components=d['components']
    blocks=d['blocks']
    roles={}
    ends=defaultdict(list)
    for b in blocks:
        for r in [b['primary'],*b.get('supporting',[])]:
            roles.setdefault(r,b['category_path'])
    for r,c in components.items():
        for p in c['pins']:
            if connected(p['net']):
                ends[p['net']].append([r,p['pin'],p.get('name')])
    records=[]
    for b in blocks:
        for r in [b['primary'],*b.get('supporting',[])]:
            c=components[r]
            if not physical(b,c,r,r in OVERRIDES.get(d['short'],{})):
                continue
            assignments=[]
            signals=set()
            power=set()
            remote=Counter()
            unidentified=False
            for p in c['pins']:
                if r in b.get('units',{}) and p.get('unit') not in b['units'][r]:
                    continue
                n=p['net']
                peers=[x for x in ends.get(n,[]) if x[0]!=r]
                assignments.append(dict(pin=p['pin'],unit=p.get('unit'),name=p.get('name'),net=n,peers=peers))
                if not connected(n):
                    continue
                rail=label(n) in ('supply','return')
                if n.upper().lstrip('/')=='VOUT' and any(
                    roles.get(other,'').startswith(('analog/converter','analog/amplifier','sensor/'))
                    and name in ('OUT','VOUT','VOUTA','VOUTB') for other,pad,name in peers):
                    rail=False
                    signals.add('AOUT')
                if rail:
                    power.add(n.lstrip('/').upper())
                else:
                    named=aliases(n)
                    signals.update(named)
                    if not named:
                        unidentified=True
                    for ref,pad,name in peers:
                        # Use pin names to explain anonymous nets only. A named SDA net
                        # cannot become SCL just because another symbol says so.
                        if not named and name and '/' not in name:
                            signals.update(aliases(name))
                        remote[ref]+=1
            if any(w in str(c.get('value','')).upper() for w in ('ICSP','AVRISP')):
                signals.add('ICSP')
            destinations=[ref for ref,_ in remote.most_common() if ref in roles and
                not roles[ref].startswith(('power_supply/bypass','indicator/','analog/resistor','configuration/','test/'))]
            types=purposes(signals,power,[roles[x] for x in destinations],unidentified,d.get('board_pattern',''))
            present={a['net'] for a in assignments if connected(a['net'])}
            if not present:
                types=['open']
            elif len(present)==1 and len(assignments)>=3 and all(connected(a['net']) and not a['peers'] for a in assignments):
                types=['prototype_strip']
            elif b['category_path'].endswith('/motor_control'):
                types=['control']
            elif b['category_path'].endswith('/motor_outputs_power'):
                types=['motor']
            elif r.startswith('BUTTON_'):
                types=['button']
            elif r.startswith(('AUDIO','SPEAKER')):
                types=['audio']
            elif b['category_path']=='connector/antenna':
                types=['antenna']
            elif b['category_path']=='programming/updi':
                types=['updi']
            devices=[]
            for x in destinations:
                other=components[x]
                path=roles[x]
                if path.startswith(('analog/','protection/','power_supply/ferrite','connector/header','connector/contact')):
                    continue
                devices.append(x+' '+(other.get('value') or path.split('/')[-1].replace('_',' ')))
            names=list(dict.fromkeys(a['net'] for a in assignments if connected(a['net']) and aliases(a['net'])))
            purpose=' + '.join(TITLES[t] for t in types)
            if types==['device'] and devices:
                purpose=devices[0][:40]+' breakout'
            reason=('Exposes '+', '.join(names[:7])+(' and more' if len(names)>7 else '')) if names else 'See pad mapping'
            if devices:
                reason+=' · connects to '+' / '.join(devices[:2])
            if types==['prototype_strip']:
                reason=str(len(assignments))+' contacts share one net without a remote component'
            if types==['open']:
                reason='No connected signal assigned in the available CAD'
            if types==['unresolved']:
                reason+=' · function needs review'
            if len(types)==1 and types[0] in USES:
                reason=USES[types[0]]+' · '+reason
            override=OVERRIDES.get(d['short'],{}).get(r)
            if override:
                types=override['types']
                purpose=override['purpose']
                reason=override['description']
            records.append(dict(block=b['id'],ref=r,types=types,purpose=purpose,description=reason,
                destinations=destinations,assignments=assignments,physical_path=b['category_path'],
                inference='unresolved' if 'unresolved' in types else 'CAD evidence'))
    return records


def annotate(d):
    records=describe(d)
    if not records:
        return
    d['header_functions']=records
    for b in d['blocks']:
        items=[x for x in records if x['block']==b['id']]
        if not items:
            continue
        b['header_types']=list(dict.fromkeys(t for x in items for t in x['types']))
        if b['category_path'] in GENERIC and len(items)==1 and b['label'].lower() in ('contact','header','pin header','pad row'):
            info=items[0]
            b['physical_label']=b['label']
            b['label']=info['purpose'][:45]
            b['physical_description']=b['description']
            b['description']=info['description']


def summary(d):
    if not d.get('header_functions'):
        return ''
    def cell(value):
        return value.replace('|','&#124;').replace('<','&lt;').replace('>','&gt;')
    lines=['### Header functions','',
           '| Header | Function | Signal access |','|---|---|---|']
    for x in d['header_functions']:
        href='oomp_normalized/presentation/functional_blocks.html#'+x['block']
        lines.append(f"| [{cell(x['ref'])}]({href}) | {cell(x['purpose'])} | {cell(x['description'])} |")
    return '\n'.join(lines)

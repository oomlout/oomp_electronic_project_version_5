"""Infer role proposals from references, terminal graph and placement. Never approve them here."""
from collections import defaultdict
from math import dist
from functools import lru_cache
import re
from ..intake.working import connected
from ..ledger.working import D,load,read,packet,inventory,base
from ...analysis.working import check

DEVICES=[
 ('sensor/environmental',r'SI70\d+|BMP\d+|BME\d+|BME\d+|SHT\d+|ADT\d+|MCP980\d|TMP\d+|HTU\d+|AHT\d+|SCD\d+|LPS\d+|DPS\d+|MS5\d+|HDC\d+|ENS\d+|SGP\d+|BME68X|CCS811'),
 ('sensor/motion',r'ADXL\d+|LSM\d+\w+|LIS\d+\w+|MMA\d+|MPU\d+|ICM\d+|BNO\d+|BMA\d+|FXOS\d+|ISM\d+'),
 ('sensor/optical',r'APDS\d+|TCS\d+|TSL\d+|LTR\d+|SI11\d+|BH17\d+|VEML\d+|VCNL\d+|VL53\w+|MLX906\d+'),
 ('sensor/current',r'INA\d+|ACS7\d+'),
 ('sensor/magnetic',r'MAG\d+|HMC\d+|MMC\d+|QMC\d+|MLX903\d+'),
 ('clock/realtime',r'DS32\d+|DS13\d+|PCF85\d+|RV30\d+'),
 ('power_supply/linear_regulator',r'MIC52\d+|AP2112K?|RT9193|XC62\d+|MCP170\d|AMS1117|VREGSOT23|LP29\d+|MIC55\d+'),
 ('power_supply/switching_converter',r'TPS6\d+|TLV62\d+|MT3608'),
 ('communication/usb_uart',r'CP210\d+|CH34\d+|FT23\d+'),
 ('drive/motor',r'TB66\d+|DRV88\d+|L29[38]|A4988'),
 ('controller/microcontroller',r'ATMEGA\d+|ATTINY\d+|STM32\w+|ESP32|ATSAM\w+|RP20\d+|RP23\d+'),
 ('memory/eeprom',r'24LC\d+|AT24C\d+'),
 ('analog/converter',r'ADS1\d+|MCP3[02]\d+|MCP47\d+'),
 ('display/panel',r'SSD13\d+|ST77\d+|ILI9\d+|SH11\d+'),
 ('level_translation/integrated',r'TXS01\d+|TXB01\d+|PCA9306|74LVC\d+|74HC4050')]
RULES=[(path,re.compile(pattern)) for path,pattern in DEVICES]
EXTRA=[
 ('sensor/optical',r'OPT40\d+|VL6180X?|STHS34PF\w+'),
 ('sensor/environmental',r'MCP9600|STTS22H|ZMOD\d+|STCC4|SFA40|MPRSERIES\w*'),
 ('sensor/motion',r'ITG3200'),('input/touch',r'CY8CMBR\d+')]
RULES.extend((path,re.compile(pattern)) for path,pattern in EXTRA)
RULES[:0]=[(p,re.compile(rx)) for p,rx in [
    ('sensor/motion',r'FXAS21002|L3GD20|IMU3000|BMI(?:270|330)|AS5600|BMA456'),
    ('sensor/optical',r'MAX44009|TMF88\d+|AK9753|MAX3010[15]|AS726X|AS73\d+'),
    ('sensor/environmental',r'SPA06003|MCP9601|SHTC3|STC31|AS3935|PASCO2|FS3000|AS6212|BMV080|GM\d{3}B?|SCD4\d|LPS28\w*'),
    ('sensor/current',r'ADE7953'),
    ('power_supply/linear_regulator',r'AP2127|SP6214|RT9080|AP7312|LP5907'),
    ('analog/switch',r'SN74LVC1G66')]]

CONFLICTS={
    '95a7a2':('U1','DPS310 / BMP280_COMBO'), '43f33f':('U1','ADXL375 / ADXL343'),
    '11c933':('U1','BME680 / BME280'), 'b8811a':('U1','T5403 / T5400'),
    'a2f44d':('X1','AS7343 / AS7341'), 'b56a90':('X1','ENS161 / ENS160'),
    'fa909c':('U1','SPA06-003 / BMP280'),
    **{k:('U1','Project variant / VL53L0X symbol') for k in ('dbf220','23ceca','98841a','188ece')}}


@lru_cache(maxsize=1)
def resolved():
    rows,old,_=inventory()
    candidates=[]
    for r in rows[:20]:
        path=base(r)/'analysis/functional_blocks.yaml'
        if path.exists():
            d=load(path)
            candidates.append((d,read(packet(r)/'proposal.yaml')[r['short']]))
    return candidates


def net_shape(parts):
    nets=defaultdict(list)
    for r,c in parts.items():
        for p in c['pins']:
            if connected(p['net']):
                nets[p['net']].append([r,p['pin'],p['unit']])
    return {n:sorted(v) for n,v in nets.items()}


def equivalent_value(left,right):
    if left['value']==right['value']:
        return True
    return (left.get('oomp_id')==right.get('oomp_id')=='electronic_capacitor_0603_100_nano_farad'
            and {left['value'],right['value']}=={'100n','0.1uF'})


def similar(parts,allow_equivalent=False):
    for ref,spec in resolved():
        table=ref['components']
        if set(parts)!=set(table):
            continue
        if not all((parts[r]['symbol'],parts[r]['footprint'])==(c['symbol'],c['footprint'])
                   for r,c in table.items()) or net_shape(parts)!=net_shape(table):
            continue
        if all(parts[r]['value']==c['value'] for r,c in table.items()):
            return ref,spec
        if allow_equivalent and all(equivalent_value(parts[r],c) for r,c in table.items()):
            nodes=[]
            for path,label,refs,detail,*values in spec['nodes']:
                roles=refs.split() if isinstance(refs,str) else refs
                if not values and any(parts[r]['value']!=table[r]['value'] for r in roles):
                    values=[[table[r]['value'] or table[r]['symbol'].split(':')[-1] for r in roles]]
                    detail+=' C4 is marked 0.1uF, equivalent to 100n in the reference.'
                nodes.append([path,label,refs,detail,*values])
            return ref,dict(spec,nodes=nodes)
    return None,None


def classify(r,c,basic):
    raw=(c['value']+' '+c['symbol'].split(':')[-1]).upper()
    # Charlieplex matrices use C<row>-<column> as a position, not a capacitor code.
    if (basic=='analog/capacitor' and re.fullmatch(r'C\d+-\d+',r)
            and c['symbol'].split(':')[-1].upper().startswith('LED')
            and 'CHIPLED' in c['footprint'].upper()
            and sorted(p.get('name') or '' for p in c['pins'])==['A','C']):
        return 'lighting/led'
    # Do not turn an AVR speed grade into extra model digits.
    raw=re.sub(r'\b(AT(?:MEGA|TINY)\d+)-(?=\d)',r'\1 ',raw)
    tokens=re.sub(r'[^A-Z0-9 ]','',raw)
    if tokens.startswith(('JUMPERSMT','SOLDERJUMPER')) or 'JUMPERSMT' in tokens:
        return 'configuration/strap'
    if 'NMOSDUAL' in tokens:
        return 'level_translation/mosfet'
    if 'CAP0603' in tokens and len(c['pins'])==2:
        return 'analog/capacitor'
    if 'SEWTAP' in tokens:
        return 'connector/sew_tab'
    if 'EASYC' in tokens and r.startswith(('K','J')):
        return 'connector/i2c/easyc'
    if 'FERRITE' in tokens:
        return 'power_supply/ferrite'
    if 'TERMINAL' in tokens and r.startswith(('J','K','X')):
        return 'connector/terminal'
    if re.match(r'^D\d',r) and ('DIODE' in tokens or '1N4148' in tokens) and 'LED' not in tokens:
        return 'analog/diode'
    if re.match(r'^(?:R|C|L|F)\d',r):
        return basic
    if 'SOLDERJUMPER' in tokens or r.startswith('SJ'):
        return 'configuration/strap'
    if 'CR1220' in tokens or 'COINCELL' in tokens:
        return 'battery/coin_cell'
    if re.match(r'^(?:J|JP|CONN|X)\d',r) and ('HEADER' in tokens or 'PINHD' in tokens):
        return 'connector/header'
    if 'QWIIC' in tokens:
        return 'connector/i2c/qwiic'
    if 'STEMMAI2CQT' in tokens:
        return 'connector/i2c/stemma_qt'
    if basic.startswith(('test/','mechanical/')):
        return basic
    for value in [tokens.split(' ')[0],tokens]:
        for path,regex in RULES:
            m=regex.search(value)
            if m:
                return path+'/'+m[0][:24].lower()
    if re.search(r'\b(?:2N7002D?|BSS138)\b',tokens):
        return 'level_translation/mosfet'
    if r.startswith('LED'):
        return 'indicator/status'
    return basic


def derive(row,parts,auto,role,rail,gnd):
    if row['short'] in CONFLICTS:
        ref,detail=CONFLICTS[row['short']]
        c=parts[ref]
        c['match_warning']=detail+' · confirm identity before reuse'
        if c['oomp_id']:
            c['candidate_id'],c['oomp_id']=c['oomp_id'],None
        auto['check']=c['match_warning']
    d,spec=similar(parts,allow_equivalent=row["short"] in {"84738c","0eba21"})
    if spec and row['short'] not in CONFLICTS:
        return {**spec,'title':row['title'],'sheet_windows_mm':{},
            'note':'Complete role values and named terminal bindings agree with '+d['short']+'. Placement checked separately.',
            'check':'Confirm markings and fitted part identity independently of the matching CAD.'}
    roles={r:classify(r,c,role(r,c)) for r,c in parts.items()}
    from ..families.working import active,roles_for,add_groups
    if active(row):
        roles=roles_for(row,parts,roles)
    if row['wave']=='D':
        from ..adapters.working import classify as contact, DATA, fanout
        roles={r:contact(r,parts[r],path) for r,path in roles.items()}
        fanout(row,parts,roles)
        roles.update(DATA.get(row['short'],{}).get('refs',{}))
        for r,path in roles.items():
            if path.startswith('connector/package_') and parts[r]['oomp_id']:
                parts[r].update(candidate_id=parts[r]['oomp_id'],oomp_id=None,
                    match_warning='Land pattern only. Fitted component not established.')
    nets={r:{p['net'] for p in c['pins'] if connected(p['net'])} for r,c in parts.items()}
    ends=defaultdict(set)
    for r,ns in nets.items():
        for n in ns:
            ends[n].add(r)
    def supply(n):
        return n.lstrip('/') in ('VDDIO','VDD_IO') or rail.match(n.lstrip('/')) or gnd.match(n.lstrip('/'))
    def bus(r):
        return {tag for tag in ['SDA','SCL'] for n in nets[r] if tag in n.upper() or
                (row['short']=='256672' and (tag,n) in [('SDA','SDX'),('SCL','SCX')])}
    def ref_order(r):
        return (roles[r],parts[r]['value'],r)
    taken=set()
    nodes=[]
    children={}
    def add(path,label,refs,desc,sub=None):
        check(not taken.intersection(refs),'overlap '+label)
        check(len(set(refs))==len(refs),'duplicate '+label)
        if not refs:
            return
        nodes.append([path,label,refs,desc])
        taken.update(refs)
        if sub:
            children['B'+str(len(nodes))]=sub
    def nest(refs):
        result=[]
        for x in refs:
            by_unit=defaultdict(list)
            for p in parts[x]['pins']:
                by_unit[p['unit']].append(p['net'] or '')
            if len(by_unit)>1 and re.match('^[QR][0-9]',x):
                for unit,ns in sorted(by_unit.items(),key=lambda u:str(u[0])):
                    function=next((role for role,pattern in [('clock','SCL'),('data','SDA'),('address','ADDR'),('indicator','-(D'),('reset','RST'),('chip_select','CS')]
                        if any(pattern in n.upper() for n in ns)),'section')
                    result.append(dict(module=function,label=x+' '+str(unit)+' '+function,refs=[x],
                        units={x:[unit]},note=' · '.join(sorted(ns))))
            else:
                result.append(dict(module=roles[x].replace('/','_'),label=x,refs=[x],
                    note=' · '.join(sorted(nets[x])) or 'No assigned signal'))
        return result
    def free():
        return sorted(set(parts)-taken,key=ref_order)
    if active(row):
        add_groups(row,nets,add,nest)
    if row['short']=='468122':
        check(nets['R10']&nets['R11']&nets['C1'] and all(nets[x]&nets['SW2'] for x in ['R10','R11'])
              and len(nets['C18']&nets['IC3'])==2,'CAN split termination')
        group=['SW2','R10','R11','C1']
        add('communication/can/split_termination','Split termination',group,'SW2 selects CAN termination',nest(group))
        add(roles['IC3'],'Charge pump',['IC3','C18'],'C18 flying capacitor',nest(['IC3','C18']))
    # Keep digital contacts on the same physical bus together, across duplicated ports.
    ports=defaultdict(list)
    for r in free():
        if roles[r].startswith('connector/i2c/') and len(bus(r))==2:
            ports[roles[r],tuple(sorted(nets[r]))].append(r)
    for (path,ns),refs in ports.items():
        group=refs+[r for r in free() if roles[r]=='connector/header' and len(bus(r))==2
                    and all(n in nets[r] for n in ns if 'SDA' in n.upper() or 'SCL' in n.upper())]
        add(path,'I2C access',group,'Shared clock and data',nest(group))
    tabs=[r for r in free() if roles[r]=='connector/sew_tab']
    if tabs:
        add('connector/sew_tab','Sew tabs',tabs,'Textile contacts',nest(tabs))
    for r in free():
        if roles[r]!='input/potentiometer' and re.match('^R[0-9]',r) and len({p['unit'] for p in parts[r]['pins']})>1:
            units=nest([r])
            add('configuration/resistor_network','Resistor array',[r],
                'Check each unit separately',units)
    for r in free():
        if re.match(r'^R\d',r) and ({'VIN+','VIN-'}<=nets[r] or
                (row['short'],r) in [('35ee05','R2'),('a23334','R5')]):
            add('sensor/current/shunt','Current shunt',[r],' · '.join(sorted(nets[r]))+' · '+parts[r]['value'])
    for r in free():
        if roles[r]!='configuration/strap' or len(nets[r])!=3 or not any(rail.match(n) for n in nets[r]):
            continue
        pull=[x for x in free() if re.match(r'^R\d',x) and bus(x) and
              any(len(ends[n])==2 and not supply(n) for n in nets[x]&nets[r])]
        if len(pull)==2 and set.union(*(bus(x) for x in pull))=={'SCL','SDA'}:
            group=sorted(pull)+[r]
            add('communication/i2c/pullups','Bus pull-ups',group,'Three-pad link, state unknown',nest(group))
    for r in free():
        if r in taken or not roles[r].startswith('indicator/'):
            continue
        private={x for n in nets[r] if not supply(n) and len(ends[n])==2 for x in ends[n] if x!=r}
        series=sorted(x for x in private if x not in taken and re.match('^R[0-9]',x))
        if len(series)==1:
            refs=[r,*series]
            ns=set.union(*(nets[x] for x in refs))
            gates=sorted({z for n in ns if not supply(n) and len(ends[n])==2 for z in ends[n]
                          if z not in taken and roles[z]=='configuration/strap'})
            refs+=gates
            external={n for x in refs for n in nets[x] if ends[n]-set(refs)}
            path='indicator/status/power' if external and all(supply(n) for n in external) else 'indicator/activity'
            add(path,'Indicator',refs,'Series branch, assembly unknown',nest(refs))
    for r in free():
        if r in taken or roles[r]!='level_translation/mosfet':
            continue
        if not bus(r) or len(nets[r])<3:
            roles[r]='analog/transistor'
            continue
        bias=[x for x in free() if re.match('^R[0-9]',x) and bus(x)&bus(r) and
              any(not supply(n) for n in nets[x]&nets[r]) and any(supply(n) for n in nets[x])]
        group=[r]+bias
        add('level_translation/mosfet/'+('dual_i2c' if len(bus(r))==2 else 'bus_channel'),
            'Bus translation',group,'Check pull-up domains',nest(group))
    pulls=[r for r in free() if roles[r]=='communication/i2c_pullup']
    if pulls:
        addr=any('ADDR' in n for r in pulls for n in nets[r])
        add('communication/i2c/pullups'+('/with_address' if addr else ''),
            'Bus and address bias' if addr else 'Bus pull-ups',pulls,'Check rail and enable links',nest(pulls))
    for r in free():
        if r in taken or not roles[r].startswith(('sensor/','controller/','power_supply/linear_regulator','clock/realtime','drive/','display/')):
            continue
        caps=[]
        for c in free():
            if roles[c]!='power_supply/bypass' or len(nets[c])<2 or not nets[c]<=nets[r]:
                continue
            near=sorted((dist(parts[c]['pad_centroid_mm'],part['pad_centroid_mm']),x)
                        for x,part in parts.items() if len(part['pins'])>=3 and nets[c]<=nets[x]
                        and not roles[x].startswith(('connector/','test/')))
            if near and near[0][1]==r and near[0][0]<8 and (len(near)<2 or near[1][0]>1.3*near[0][0]):
                caps.append(c)
        refs=[r]+caps
        title=parts[r]['value'] or roles[r].split('/')[-1]
        add(roles[r],title,refs,'Local bypass inferred' if caps else roles[r].split('/')[0].replace('_',' '),nest(refs) if caps else [])
    for r in free():
        path=roles[r]
        if path.startswith('analog/') and bus(r) and any(supply(n) for n in nets[r]) and r.startswith('R'):
            path='communication/i2c_bias'
        if path=='configuration/strap' and any(re.search('ADDR|ADR|SA0|A[01]$',n.upper()) for n in nets[r]):
            path='configuration/address'
        if path.startswith('analog/') and re.match('^R[0-9]',r) and any(re.search('ADDR|ADR|SA0',n.upper()) for n in nets[r]):
            path='configuration/address_bias'
        add(path,path.split('/')[-1].replace('_',' ').capitalize(),[r],parts[r]['value'] or parts[r]['symbol'])
    check(taken==set(parts),'component conservation')
    edges=[]
    owners={r:i for i,item in enumerate(nodes) for r in item[2]}
    for n,refs in sorted(ends.items()):
        ids=sorted({owners[r] for r in refs})
        if not supply(n) and 1<len(ids)<=12:
            edges.extend([ids[0],x,n,n] for x in ids[1:])
    return dict(auto,nodes=nodes,nested=children,edges=edges)

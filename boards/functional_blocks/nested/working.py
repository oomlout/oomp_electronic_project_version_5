"""Human display numbers and shared subcircuits within their parent module."""
from collections import defaultdict
from ..common.working import CONFIG, ROOT, read, save
from ..analysis.working import check


def numbers(results):
    return {b['part_id']:b['design_name'] for d,*_ in results for b in d['blocks']}


def children(block,parts):
    path=block['category_path']
    refs=[block['primary'],*block['supporting']]
    entries=[]
    if path.startswith('indicator/'):
        pairs=[refs[i:i+2] for i in range(0,len(refs)-1,2)]
        if path=='indicator/status/power':
            pairs=[refs]
        for pair in pairs:
            if path=='indicator/status/xbee' and pair==refs[6:8]:
                pair=pair+['SJ1']
            module='indicator_led_power_good' if path=='indicator/status/power_good' else 'indicator_led_series'
            entries.append(dict(module=module,label='LED '+pair[0],refs=pair,
                                note=' · '.join(r+' '+parts[r]['value'] for r in pair)))
    if path.startswith('connector/'):
        for r in refs:
            if not r.startswith(('J','CONN','X','TP')):continue
            pins=[p for p in parts[r]['pins'] if p.get('name') not in ('MT','SHLD','SHIELD') and p.get('net')]
            pins.sort(key=lambda p:(not p['pin'].isdigit(),int(p['pin']) if p['pin'].isdigit() else p['pin']))
            qt=parts[r]['value'].upper().replace(' ','_') in ('STEMMA_I2C_QT','QWIIC','QWIIC_RIGHT_ANGLE')
            qt=qt or (path=='connector/i2c/qwiic' and 'QWIIC_CONNECTOR' in parts[r]['symbol'].upper())
            kind='header' if path.startswith('connector/i2c/') else path.split('/')[-1]
            if r.startswith('TP'):
                kind='test_point'
            entries.append(dict(module='pinout_stemma_qt_qwiic' if qt else 'pinout_'+kind,
                       label=('QT / Qwiic ' if qt else 'Pinout ')+r, refs=[r],
                       note=' · '.join(p['pin']+' '+p['net'] for p in pins)))
    authored=block.get('nested',[])
    entries=[auto for auto in entries if not any(
        set(child['refs'])==set(auto['refs']) and not child.get('units') for child in authored)]
    for item in authored:
        check(set(item['refs'])<=set(refs),item)
        entries.append(item)
    return entries

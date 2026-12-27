"""Explicit corrections from independent source reviews. Assert each affected boundary."""
from collections import defaultdict
from ...analysis.working import check
from ..ledger.working import HERE,read

IDS={'90f004','a43686','7970c5','69f007','b6a500','0cc5a5','522cc1','4dc7a7','256672','f7782f',
     '4afe56','17f708','eea23a','2bef46','31610c','a4c0ba'}
REVIEW=read(HERE/'corrections/c_review.yaml')
IDS.update(REVIEW)


def correct(row,parts,spec,issues):
    k=row['short']
    if k not in IDS:
        return spec
    if k=='489b92':
        check('MICRO' in parts['U2']['symbol'] and
              all(p['net']=='TEMP_DAT' for p in parts['U2']['pins'] if p['name'] in ('P12','P13')),'micro:bit host')
        check({p['pin'] for p in parts['J10']['pins'] if p['name']=='DTR' and not p['net']}=={'1','1-2'},'DTR lands')
        changes={'U2':('connector/host/microbit','micro:bit host'),
            'J10':('connector/serial','Serial target'),'J2':('connector/modular','Rain meter'),
            'J3':('connector/modular','Wind meter'),'R10':('analog/rail_bias','WDIR bias'),
            'R11':('analog/rail_bias','TEMP_DAT bias'),'R1':('configuration/mode_bias','CS bias')}
        for node in spec['nodes']:
            if node[2][0] in changes:
                node[:2]=changes[node[2][0]]
            if node[2][0]=='J10':
                node[3]='DTR lands 1 and 1-2 share a package bridge, no external net.'
        return spec
    if k in REVIEW:
        issues.append(REVIEW[k])
        spec['check']=REVIEW[k]
        return spec
    nets={r:{p['net'] for p in c['pins'] if p['net'] and not p['net'].startswith('unconnected-')} for r,c in parts.items()}
    blocks=[(node,spec['nested'].get(f'B{i}',[])) for i,node in enumerate(spec['nodes'],1)]
    def group(refs,path,title,description,children=None):
        for b,c in blocks[:]:
            if not set(b[2]).intersection(refs):
                continue
            check(set(b[2])<=set(refs),(k,b[2],'partial replacement'))
            blocks.remove((b,c))
        if not children:
            children=[(r,r,[r]) for r in refs]
        entries=[dict(module=role,label=label,refs=members,note=' · '.join(sorted(set.union(*(nets[r] for r in members)))))
                 for role,label,members in children]
        blocks.append(([path,title,refs,description],entries))
    if k in ('90f004','a43686','7970c5'):
        signal='LED_EN' if k=='7970c5' else 'INT'
        check(signal in nets['Q3']&nets['R6'] and nets['LED1']&nets['Q3'],'illumination gate')
        lamp=['LED1']+(['R5'] if k=='7970c5' else [])
        group(['Q3','R6',*lamp],'drive/illumination/mosfet','Illumination',signal+' controls Q3',
              [('illumination_gate','Gate and bias',['Q3','R6']),('illumination_led','Sensor lamp',lamp)])
    if k in ('69f007','b6a500','0cc5a5','31610c','a4c0ba'):
        names={'69f007':('tmp102','TMP102'),'b6a500':('adxl345','ADXL345'),'0cc5a5':('mpu6050','MPU6050')}
        code,title=names.get(k,('scd4x','SCD40/41 family'))
        target=next(n for n,c in blocks if n[2][0]=='U1')
        target[0]=target[0].rsplit('/',1)[0]+'/'+code
        target[1]=title
        for node,children in blocks:
            if node is target:
                for item in children:
                    if item['refs']==['U1']:
                        item['module']=target[0].replace('/','_')
        if code=='scd4x':
            issues.append('SCD40 and SCD41 assembly variant unresolved')
    if k in ('522cc1','f7782f'):
        a,b,j=('R1','R2','SJ1') if k=='522cc1' else ('R4','R5','I2C0')
        check('VDDIO' in nets[j] and all(len(nets[x]&nets[j])==1 for x in (a,b)) and
              {'SDA','SCL'}<=nets[a]|nets[b] and not nets[a]&nets[b],'bias boundary')
        group([a,b,j],'communication/i2c/pullups','Bus pull-ups','VDDIO via '+j,
              [('bus_bias','SDA and SCL',[a,b]),('shared_link','VDDIO link',[j])])
    if k=='256672':
        check(not nets['J1']&nets['J2'] and all({'SCX','SDX'}<=nets[r] for r in ('J2','J4','J5')),'primary and auxiliary isolation')
        # The old combined leaf must be removed as a whole before the split.
        for b,c in blocks[:]:
            if set(b[2])&{'J1','J2','J4','J5'}:
                check(set(b[2])<={'J1','J2','J4','J5'},'extra header membership')
                blocks.remove((b,c))
        group(['J2','J4','J5'],'connector/i2c/qwiic','Primary bus','SCX and SDX')
        group(['J1'],'connector/header/auxiliary','Auxiliary bus','ASCL, ASDA and interrupts')
        check({'SCX','SDX'}<=nets['R1']|nets['R7'] and all(nets[r]&nets['J3'] for r in ('R1','R7')),'strap endpoints')
        group(['R1','R7','J3'],'communication/i2c/pullups','Bus pull-ups','SCX and SDX via J3')
    if k=='4dc7a7':
        check('TO_CAP_PLATE' in nets['R6'] and nets['R6']&nets['U1'],'touch input')
        group(['U1','R6'],'input/touch/cy8cmbr3102','Touch input','CS0 through R6 to TO_CAP_PLATE')
    if k=='4afe56':
        spec['note']='DS3231 with coin cell backup. Source schematic and PCB ground IC2 pins 5 to 12. The exported netlist isolates them.'
    if k in ('17f708','eea23a','2bef46'):
        issues.append({'17f708':'LIS331 title and LIS3DHTR symbol disagree','eea23a':'FPC2534 title and FPC2354 value disagree',
                       '2bef46':'U3 marked MIC5219 3.3V on a 2.8V named rail. Verify assembly.'}[k])
        if k=='17f708':
            p=parts['U1']
            p.update(match_warning=issues[-1],candidate_id=p['oomp_id'] or p['candidate_id'],oomp_id=None)
    owners=defaultdict(set)
    for i,(b,children) in enumerate(blocks):
        for r in b[2]:
            for n in nets[r]:
                owners[n].add(i)
    links=[]
    for n,ends in sorted(owners.items()):
        if len(ends)>1 and n not in ('GND','VCC','3.3V','+3V3'):
            links.extend([[min(ends),target,n,n] for target in sorted(ends)[1:]])
    return dict(spec,nodes=[b for b,c in blocks],nested={f'B{i}':c for i,(b,c) in enumerate(blocks,1) if c},edges=links)

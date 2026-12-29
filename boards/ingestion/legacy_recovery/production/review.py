"""Recheck finished proposals and summarize evidence for review. No automatic approval."""
from collections import Counter
import re,traceback
from boards.ingestion.collect.catalogue import ROOT,CONFIG,inventory,read,load,short,checksum,require
from boards.ingestion.collect.transfer import utc
from boards.functional_blocks.catalogue.intake.working import inspect
from boards.functional_blocks.catalogue.partition.working import partition
from boards.ingestion.expansion.classify import profile,RULES
from .intake import RUN,put
from .report import cell,rel
from kicad_agents.work_queue import queue_lock

# Both project identity and actual CAD signals are required. Only written to drafts.
EXTRA=[
 ('adapter/debug','adapter AtomBusMon','74LVC4245|6502|6809|Z80'),
 ('adapter/carrier','gem1-adapter','zGlue-GEM1'),
 ('adapter','breakout_DIN4','DIN4_PWR'),
 ('adapter','msop10_tsop14|sot23-6|tsop28','MSOP|SOT-23|SOT23|TSOP'),
 ('power/distribution','power_distributor|power.bus|ServoPower|gpu_power','TO_PSU|CONN|Conn_|GND'),
 ('interface/can','CanHat','MCP25|TCAN|TJA10'),
 ('analog/switch','Analog Switch Matrix','4066|DG4|CD40|SW_SP'),
 ('analog/switch','sky13','SKY13'),
 ('analog/signal_generator','LFO Main','TL07|LM1|NE55'),
 ('audio/effects','Phase Shifter|VCF Main|VCA Main','TL07|LM1|CA3|2N5'),
 ('audio','Noise Cornucopia|4CH Mixer','TL07|LM1|BC5'),
 ('audio/amplifier','preamp','TL07|NE553|LM3|MCP6'),
 ('analog/multiplexer','multiplexer','40[56]|74HC'),
 ('input/potentiometer','^pot |^trim ','Potentiometer|Trimmer'),
 ('sensor/motion/imu/nine_axis','lsm9ds1|imu-v3','LSM9DS1|BNO055'),
 ('sensor/optical/reflective','line-bricklet','CNY70'),
 ('sensor/moisture','moisture','MCP3425|ICM7555'),
 ('sensor/optical/ambient_light','ambient-light','LTR-329'),
 ('analog/amplifier','analog-in','TLV272'),
 ('analog/dac','analog-out','MCP4725'),
 ('interface','arinc429','HI-3593'),
 ('sensor/environmental/atmospheric_pressure','barometer','LPS22'),
 ('mcu','breakout_xmc1300','XMC1'),
 ('sensor/environmental/carbon_dioxide','co2','SCD30|K30'),
 ('sensor/magnetic/compass','compass','MMC5883'),
 ('sensor/optical/distance/time_of_flight','distance-ir','VL53'),
 ('sensor/ultrasonic','distance-us','HRLV-EZ|LMV358'),
 ('interface/rs485','dmx','ADM3485'),
 ('input/button','dual-button|rgb-led-button','TACT_SWITCH|RGB_SWITCH'),
 ('drive/relay','dual-relay|quad-relay','ORWH|CPC1020'),
 ('gnss','gps-v','FireFlyX1|PA1616'),
 ('sensor/magnetic/hall_switch','hall-effect','AH180'),
 ('sensor/magnetic/linear_hall','hall-effect','DRV5053'),
 ('interface/isolation','industrial-digital-in|industrial-counter','LTV846|TLP2367'),
 ('drive','industrial-digital-out|industrial-push-pull','VN7140|IFX007'),
 ('analog/adc','industrial-dual-0-20ma','MCP3423'),
 ('input/joystick','joystick','JOYSTICK'),
 ('sensor/load_cell','load-cell','HX711'),
 ('sensor/optical/infrared/presence','motion-detector','AM612'),
 ('input/potentiometer','motorized-linear-poti','MOTORIZED_POTI'),
 ('input/touch','multi-touch','MPR121'),
 ('radio/nfc','nfc','PN7150'),
 ('display/oled','oled-64x48','OLED066'),
 ('sensor/environmental/weather','outdoor-weather','RFM210'),
 ('sensor/environmental/particulate_matter','particulate-matter','PMS7003'),
 ('audio/speaker','piezo-speaker','PT-4532|ICM7555'),
 ('power/converter','power-supply','TPS55340'),
 ('sensor/temperature/rtd','ptc','MAX31865'),
 ('clock/realtime','real-time-clock','PCF85263'),
 ('lighting/rgb','rgb-led-bricklet','RGB'),
 ('interface/rs232','rs232','SP3232'),
 ('interface/rs485','rs485','SP3491'),
 ('display/seven_segment','segment-display','TM1637'),
 ('adapter','stack-breakout','STACK-DOWN'),
 ('sensor/temperature/contact','temperature-v2','STS3'),
 ('sensor/temperature/thermocouple','thermocouple','MAX31856'),
 ('sensor/optical/ultraviolet','uv-light','VEML6070'),
 ('sensor/current','voltage-current','INA226'),
 ('sensor/environmental/humidity','humidity','SHT3'),
]


def proposal(v,row):
    key=v['key']
    file=RUN/'proposals'/(key+'.json')
    doc=load(file)
    name=row['id']
    require(doc['project_id']==name and doc['short']==short(name),'Proposal identity changed')
    if any(s.startswith('unexpected copper') for s in doc['issues']):
        data=read(ROOT/CONFIG/name/'working.yaml')
        r=dict(project_id=name,owner=data['project_github_user'],title=doc['title'],short=short(name),wave='Next',
            batch='N%03d'%v['batch'],source='kicad',routing_hints='',survey_tags='')
        new=partition(r,inspect(r),{})
        require(doc['terminal_count']==new['terminal_count'] and doc['components'].keys()==new['components'].keys(),
                'Terminal count or component identity changed')
        if new['issues']!=doc['issues']:
            doc=new
            file=RUN/'rechecked'/(key+'.json')
            put(file,doc)
    result=dict(key=key,id=name,project=v['project'],repo=v['repository'],proposal=rel(file),sha256=checksum(file),
                terminals=doc['terminal_count'],issues=doc['issues'],blocks=len(doc['blocks']))
    if not doc['issues']:
        try:spec=profile(v,doc)
        except ValueError as exc:
            if 'Review primary pattern' not in str(exc):raise
        else:
            draft=RUN/'drafts'/(key+'.json')
            put(draft,dict(key=key,id=name,revision=v['revision_sha'],spec=spec))
            result.update(pattern='/'.join(spec['pattern'][1:]),signal=spec['derivation']['pattern_signal'],draft=rel(draft))
    return result


def review():
    rows=load(RUN/'intake.json')
    results=[]
    checks=RUN/'checks'
    for v in inventory():
        k=v['key']
        if k not in rows or not (RUN/'build'/(k+'.json')).exists():continue
        status=load(RUN/'build'/(k+'.json'))
        if not status.get('modules'):continue
        checkpoint=checks/(k+'.json')
        if checkpoint.exists():
            r=load(checkpoint)
            require(r['sha256']==checksum(RUN/r['proposal']),'Proposal drift')
        else:
            try:r=proposal(v,rows[k])
            except Exception:
                put(RUN/'errors'/(k+'-proposal.log'),traceback.format_exc())
                continue
            put(checkpoint,r)
        results.append(r)
    ok=sum(not r['issues']for r in results)
    labels=Counter(r['pattern']for r in results if r.get('pattern'))
    put(RUN/'classification.json',dict(utc=utc(),proposals=len(results),clean=ok,patterns=labels,boards=results))
    lines=['# Circuit review','',f"{ok} of {len(results)} proposals have no terminal partition issues. "
           f"{sum(labels.values())} have draft profiles covering {len(labels)} board patterns.",
           '', 'These are machine proposals for review. A draft records the matching project and CAD evidence. No shared pattern membership was changed.',
           '', '| Project | Terminals | Proposed blocks | Pattern | Evidence or first issue |','|---|---:|---:|---|---|']
    for r in results:
        label=cell(r['repo']+' · '+r['project'])
        pattern=f"[{r['pattern']}]({r['draft']})" if r.get('draft') else 'Review'
        reason=r.get('signal') or (r['issues']or['Needs pattern evidence'])[0]
        lines.append(f"| [{label}]({r['proposal']}) | {r['terminals']} | {r['blocks']} | {pattern} | {cell(reason)[:140]} |")
    put(RUN/'circuits.md','\n'.join(lines)+'\n')
    print(len(results),ok,sum(labels.values()),flush=True)


if __name__=='__main__':
    with queue_lock(RUN/'reviews'):
        RULES[:0]=EXTRA
        try:review()
        finally:del RULES[:len(EXTRA)]

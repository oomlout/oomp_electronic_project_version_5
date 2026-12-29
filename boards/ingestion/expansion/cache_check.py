"""Compare historical source bytes and test a recovered cache in temporary KiCad files."""
import json,re,tempfile
from pathlib import Path,PurePosixPath as P
from hashlib import sha256
from .cache_trial import ROOT as site,payload
from .inventory import D,put
from .acquire import request,quote,FULL
from boards.ingestion.legacy_board.working import upgrade as upgrade_board
from boards.ingestion.legacy_schematic.working import upgrade as upgrade_sheet
from kicad_agents.kicad_cli import find_kicad_cli

def check_sources(v):
    k=v['key']
    hist=json.loads((site/'history'/(k+'.json')).read_bytes())
    x=json.loads((site/'libraries'/(k+'.json')).read_bytes())
    tree=json.loads((site/'library_trees'/x['repo']/(x['rev']+'.json')).read_bytes())
    if not (x['rev']==tree['commit']==hist['revision']==v['revision_sha'] and
            x['repo']==tree['repo']==hist['repo']==v['repository'] and x['pcb']==str(P(v['path']).with_suffix('.kicad_pcb'))
            and hist['path']==str(P(v['path']).with_name(P(v['path']).stem+'-cache.lib'))):
        raise ValueError('Check history identity')
    cache=next(c for c in hist['copies'] if c['same_schematic'])
    old=cache['commit']
    if not FULL.fullmatch(old):raise ValueError('Malformed ancestor')
    base=f"https://raw.githubusercontent.com/{x['repo']}/{old}/"
    matches={}
    for ext in ['.kicad_pcb','.sch','.pro','.kicad_pro']:
        n=str(P(x['pcb']).with_suffix(ext))
        if n not in tree['files'] and ext=='.kicad_pro':continue
        raw=payload(tree,n)
        if request(base+quote(n),8_388_608)!=raw:raise ValueError('Changed historical project member '+n)
        matches[n]=sha256(raw).hexdigest()
    raw=request(base+quote(hist['path']),8_388_608)
    if sha256(raw).hexdigest()!=cache['sha256'] or not raw.startswith(b'EESchema-LIBRARY Version '):
        raise ValueError('Changed historical cache')
    return raw,dict(commit=old,path=hist['path'],sha256=cache['sha256'],unchanged=matches)

def diagnostic(v):
    raw,evidence=check_sources(v)
    result=dict(evidence=evidence)
    with tempfile.TemporaryDirectory(prefix='oomp-cache-test-') as tmp:
        d=Path(tmp)/'publish/original_converted'
        d.mkdir(parents=True)
        (d/'working-cache.lib').write_bytes(raw)
        for n,sha in evidence['unchanged'].items():
            data=request(f"https://raw.githubusercontent.com/{v['repository']}/{v['revision_sha']}/"+quote(n),8_388_608)
            if sha256(data).hexdigest()!=sha:raise ValueError('Changed CAD')
            (d/('working'+P(n).suffix)).write_bytes(data)
        pcb=d/'working.kicad_pcb'
        source=Path(tmp)/'original.kicad_pcb'
        source.write_bytes(pcb.read_bytes())
        if b'(module ' in pcb.read_bytes():upgrade_board(pcb)
        try:result['comparison']=upgrade_sheet(d,find_kicad_cli(),source)
        except ValueError as error:
            if str(error)!='Legacy netlist differs from PCB pad groups':raise
            result['error']=str(error)
            if v['key']=='8b3bd239a5d5':
                # A diagnostic comparison only. Restore nothing to the source workspace.
                text=pcb.read_text('utf8')
                original=source.read_text('utf8')
                sheet=(d/'working.sch').read_text('utf8')
                changes=[]
                for label,ident in [('RESET','5ECB7E79'),('BOOT','5ECB9728')]:
                    ref=label+'1'
                    if (original.count('(path /'+ident+')')!=1 or sheet.count('U 1 1 '+ident)!=1
                        or f'L Switch:SW_Push {ref}\nU 1 1 {ident}\n' not in sheet):
                        raise ValueError('Legacy path conflict')
                    module=original.split('(path /'+ident+')')[1].split('\n  )')[0]
                    symbol=sheet.split('U 1 1 '+ident)[1].split('$EndComp')[0]
                    if (f'(fp_text reference {label} ' not in module or f'(fp_text value {label} ' not in module
                        or f'F 1 "{label}"' not in symbol or 'F 2 "Button_Switch_SMD:SW_SPST_TL3342"' not in symbol
                        or not original.split('(path /'+ident+')')[0].rsplit('(module ',1)[-1].startswith('Button_Switch_SMD:SW_SPST_TL3342 ')):
                        raise ValueError('Legacy switch drift')
                    token=f'(property "Reference" "{label}"'
                    if text.count(token)!=1 or f'(property "Reference" "{ref}"' in text:raise ValueError('Ambiguous PCB display label')
                    text=text.replace(token,f'(property "Reference" "{ref}"')
                    changes.append(dict(path=ident,pcb=label,schematic=ref))
                pcb.write_text(text,encoding='utf8')
                result['aliases']=changes
                result['diagnostic_only']=upgrade_sheet(d,find_kicad_cli(),source)
    return result

if __name__=='__main__':
    from .inventory import all_rows
    for v in all_rows():
        p=site/'history'/(v['key']+'.json')
        if not p.exists() or not any(c['same_schematic'] for c in json.loads(p.read_bytes())['copies']):continue
        record=diagnostic(v)
        put(site/'validated_history'/p.name,record)
        print(v['key'],record.get('error','passed'),record.get('comparison',record.get('diagnostic_only',{})).get('connected_pins'),flush=True)


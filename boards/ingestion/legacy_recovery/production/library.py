"""Keep recovered definitions separate from original CAD. Revalidate at conversion."""
import json
from pathlib import Path
import re
from boards.definitions.working import read
from boards.definitions.sources.working import checksum
from ..recover.sources import require, WORK, sha, load
from ..recover import compat,check


def eligible(proof):
    if proof['status']=='net_match_review':
        from ..recover.review import only_marks
        return only_marks(proof)
    return (proof['status']=='pin_match' and proof['pins']==proof['numbered_pads'] and proof['nets']>0
            and proof['board_sha256']==proof['sheet_sha256'] and not proof.get('unconnected_board_only')
            and not any(proof[n]for n in ('unmatched_pins','unmatched_pads','unmatched_references','board_only','sheet_only')))


def payload(r):
    key=r['key']
    require(re.fullmatch('[0-9a-f]{12}',key),'Bad recovery key')
    folder=WORK/('review' if r['status']=='pin_match' else 'fiducial_review')/key/'original_recovered'
    for name in ('working-cache.kicad_sym','evidence.json','comparison.json'):
        require(checksum(folder/name)==r['files'][name],'Changed recovery '+name)
    ev=load(folder/'evidence.json')
    proof=load(folder/'comparison.json')
    require(eligible(proof) and proof['status']==r['status'] and not ev['original_cache'],'Unverified recovery')
    require(ev['original']['key']==key,'Wrong recovery')
    for entry in ev['symbols']:
        entry.pop('path',None)
    ev['comparison']=proof
    raw=(json.dumps(ev,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
    cache=(folder/'working-cache.kicad_sym').read_bytes()
    info=dict(key=key,cache_sha256=sha(cache),evidence_sha256=sha(raw),nets=proof['nets'],
              connectivity=proof['board_sha256'],unconnected_fiducials=len(proof.get('unconnected_board_only',[])))
    return info,raw,cache


def install(cfg,row):
    meta=row['symbol_recovery']
    key=meta['key']
    require(re.fullmatch('[0-9a-f]{12}',key),'Bad recovery key')
    area='fiducial_review' if meta['unconnected_fiducials'] else 'review'
    info,raw,cache=payload(load(WORK/area/key/'result.json'))
    require(info==meta,'Different library receipt')
    dest=cfg/'recovery'
    dest.mkdir()
    (dest/'evidence.json').write_bytes(raw)
    (dest/'working-cache.kicad_sym').write_bytes(cache)


def verified(cfg,manifest):
    info=manifest['symbol_recovery']
    evidence=cfg/'recovery/evidence.json'
    lib=cfg/'recovery/working-cache.kicad_sym'
    require(all(p.resolve()==p for p in (evidence,lib)) and checksum(evidence)==info['evidence_sha256']
            and checksum(lib)==info['cache_sha256'],'Changed recovered symbol files')
    ev=load(evidence)
    orig=ev['original']
    files={f['path']:f['sha256']for f in manifest['files']}
    require(not ev['original_cache'] and orig['key']==info['key'] and orig['revision']==manifest['upstream_commit']
            and all(files['working'+ext]==v['sha256'] for ext,v in orig['files'].items())
            and eligible(ev['comparison']) and ev['comparison']['board_sha256']==info['connectivity'],
            'Recovery evidence or original CAD changed')
    return lib


def inputs(cfg,manifest):
    verified(cfg,manifest)
    return dict(manifest['symbol_recovery'],recipes=[checksum(Path(p))for p in (__file__,compat.__file__,check.__file__)])


def translate(cfg,folder,work):
    from boards.ingestion.legacy_schematic.working import convert
    manifest=read(cfg/'original/source_manifest.yaml')
    lib=verified(cfg,manifest)
    for f in manifest['files']:
        if f['path']!='working.kicad_pcb':
            require(checksum(folder/f['path'])==f['sha256'],'Changed source '+f['path'])
    sheet=work/'working.sch'
    sheet.write_bytes(compat.sheet_copy((folder/'working.sch').read_bytes())[0])
    return convert(sheet,compat.conversion_cache(lib,work/'comparison.kicad_sym'))


def confirm(cfg,source,listing,refs):
    ev=load(cfg/'recovery/evidence.json')
    require(checksum(source)==ev['original']['files']['.kicad_pcb']['sha256'],'Changed original PCB')
    proof=check.compare(source.read_bytes(),listing,refs)
    old=ev['comparison']
    require(eligible(proof) and all(proof.get(k)==old.get(k) for k in
        ('status','pins','nets','numbered_pads','board_sha256','sheet_sha256')) and
        proof.get('unconnected_board_only',[])==old.get('unconnected_board_only',[]),'Recovered netlist changed')
    return dict(original_cache=False,unconnected_fiducials=proof.get('unconnected_board_only',[]),
                pins=proof['pins'],board_sha256=proof['board_sha256'])

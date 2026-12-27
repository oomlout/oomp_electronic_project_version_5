"""Re-export verified legacy snapshots to new local evidence folders, never to original CAD."""
import gzip
import xml.etree.ElementTree as ET
from collections import defaultdict
from boards.ingestion.legacy.export.working import export
from ..ledger.working import D,ROOT,put,digest,load,check,base


def groups(values):
    return sorted(sorted(g) for g in values if g)


def recover(k,item):
    comparison=item['comparison']
    historical=comparison.get('parent_manifest')
    manifest=ROOT/historical if historical else ROOT/'config/part_details'/item['project_id']/'original/source_manifest.yaml'
    if historical:
        check(digest(manifest)==comparison['parent_manifest_sha256'],'historical manifest')
        check(comparison['parent_sheet_and_project_identical'],'sheet or project difference')
    dest=D/'repair/exports'/k
    dest.parent.mkdir(exist_ok=True,parents=True)
    commit=comparison['parent_commit'] if historical else item['commit']
    if not dest.exists():
        export(manifest.parent,dest,expected_commit=commit)
    receipt=load(dest/'receipt.json')
    check(receipt['manifest_sha256']==digest(manifest) and receipt['upstream_commit']==commit,'legacy fingerprint')
    for f,h in receipt['outputs'].items():
        check(digest(dest/f)==h,'legacy output')
    xml=ET.parse(dest/'netlist.xml')
    names=comparison.get('path_aliases',{})
    logical=[{(names.get(n.get('ref'),n.get('ref')),n.get('pin')) for n in net.findall('node')} for net in xml.findall('./nets/net')]
    path=base(item)/'mcp_assets/features.json.gz'
    physical=[{(p['reference'],p['number']) for p in features if p['kind']=='pad'}
              for net,features in load_features(path).items() if net]
    return dict(historical=bool(historical),path_aliases=names,parent_pcb_identical=comparison.get('parent_pcb_identical'),
                commit=commit,source_manifest=manifest.relative_to(ROOT).as_posix(),
                matches=groups(logical)==groups(physical),groups=len(groups(logical)),terminals=sum(map(len,logical)),
                copper_sha256=digest(path),receipt_sha256=digest(dest/'receipt.json'),
                differences=[g for g in groups(logical) if g not in groups(physical)])


def load_features(path):
    import json
    return json.loads(gzip.decompress(path.read_bytes()))


def legacy(row,verify):
    """Only recover connected terminals. Missing unit placement remains a review issue."""
    k=row['short']
    outcome=load(D/'repair/recovery.json').get(k,{})
    if not outcome.get('matches'):
        return
    dest=D/'repair/exports'/k
    verify(dest/'receipt.json',outcome['receipt_sha256'])
    receipt=load(dest/'receipt.json')
    manifest=ROOT/outcome['source_manifest']
    verify(manifest,receipt['manifest_sha256'])
    for name,h in receipt['outputs'].items():
        verify(dest/name,h)
    verify(base(row)/'mcp_assets/features.json.gz',outcome['copper_sha256'])
    from ..families.working import active
    if active(row):
        from .placed.working import checked
        return checked(row,outcome,verify)
    xml=ET.parse(dest/'netlist.xml')
    pins=defaultdict(list)
    for n in xml.findall('./nets/net'):
        for node in n.findall('node'):
            pins[node.get('ref')].append(dict(pin=node.get('pin'),net=n.get('name'),
                name=node.get('pinfunction'),unit='legacy'))
    symbols=[]
    for c in xml.findall('./components/comp'):
        ref=c.get('ref')
        symbols.append(dict(reference=ref,symbol=c.find('libsource').get('part'),value=c.findtext('value',''),
            footprint=c.findtext('footprint',''),sheet='/',placements=[],pins=pins[ref]))
    return dict(symbols=symbols,sheets=[dict(page=1,name='/',source='legacy export')],legacy=outcome,
                source_sha256=receipt['manifest_sha256'],warnings=['Legacy XML has no placement or unit evidence.'])


def main():
    output=D/'repair/recovery.json'
    records=load(output) if output.exists() else {}
    for k,item in load(D/'repair/diagnostic.json').items():
        comp=item.get('comparison') or {}
        if comp.get('parent_manifest') or comp.get('scratch_legacy_inputs_identical'):
            if records.get(k,{}).get('derived'):
                # The derivation has an independent manifest and alias receipt.
                from .graphics.working import main as graphics
                graphics()
                records=load(output)
                continue
            try:
                records[k]=recover(k,item)
                print(k,records[k]['matches'],records[k]['terminals'],flush=True)
            except Exception as exc:
                records[k]=dict(error=str(exc))
                print(k,str(exc)[:140],flush=True)
            put(output,records)


if __name__=='__main__':
    main()

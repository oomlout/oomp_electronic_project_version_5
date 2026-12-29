"""Reopen isolated schematics without sidecar libraries and compare to original board bytes."""
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

from .check import compare
from .review import verify_record
from .select import execute
from .sources import WORK, load, put, require, sha
from .working import utc


def verify(folder):
    r=load(folder/'result.json')
    rec=folder/'original_recovered'
    verify_record(r,rec)
    require(r['status']=='pin_match' and folder.name==r['key'],'Unexpected packet')
    pcb=(folder/'original/working.kicad_pcb').read_bytes()
    receipt=load(rec/'evidence.json')['original']
    for ext,item in receipt['files'].items():
        require(sha((folder/'original'/('working'+ext)).read_bytes())==item['sha256'],'Source drift')
    refs={c.get('ref') for c in ET.parse(rec/'connections.xml').findall('./components/comp')}
    with TemporaryDirectory(dir=WORK) as tmp:
        sheet=Path(tmp)/'working.kicad_sch'
        sheet.write_bytes((rec/sheet.name).read_bytes())
        net=sheet.with_suffix('.xml')
        execute('sch','export','netlist','--format','kicadxml','-o',net,sheet)
        proof=compare(pcb,net,refs)
    old=load(rec/'comparison.json')
    require(proof['status']=='pin_match' and all(proof[k]==old[k] for k in
            ('pins','nets','numbered_pads','connected_pins','board_sha256','sheet_sha256')),
            'Isolated export mismatch '+folder.name)
    return dict(key=folder.name,schematic=r['files']['working.kicad_sch'],
                pcb=sha(pcb),connectivity=proof['board_sha256'],pins=proof['pins'],nets=proof['nets'])


def main():
    version=execute('version').decode().strip()
    records=load(WORK/'pin_matches.json')
    folders={p.parent.name:p.parent for p in (WORK/'review').glob('*/result.json')}
    require(set(folders)=={r['key'] for r in records} and len(folders)==len(records)>0,'Inspection set differs')
    verified=[]
    for r in records:
        folder=folders[r['key']]
        require(load(folder/'result.json')['files']==r['files'],'Inspection packet differs')
        verified.append(verify(folder))
        if len(verified)%20==0:print(len(verified),'verified',flush=True)
    put(WORK/'standalone.json',dict(utc=utc(),kicad=version,records=verified))
    print(len(verified),'standalone schematics verified with KiCad',version)


if __name__=='__main__':main()

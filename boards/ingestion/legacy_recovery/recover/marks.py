"""Provide inspection schematics for fiducial-only differences, never pin matches."""
from pathlib import Path
from tempfile import TemporaryDirectory
from boards.ingestion.legacy_schematic.working import convert
from .check import compare
from .compat import sheet_copy,conversion_cache
from .review import only_marks,verify_record
from .select import execute
from .sources import WORK,load,put,require,sha
from .working import utc


def inspect(row):
    base=WORK/'fiducial_review'/row['key']
    rec=base/'original_recovered'
    verify_record(row,rec)
    original=base/'original'
    proof=load(rec/'comparison.json')
    require(only_marks(proof) and row['status']=='net_match_review','Wrong review class')
    receipt=load(rec/'evidence.json')['original']
    for ext,item in receipt['files'].items():
        require(sha((original/('working'+ext)).read_bytes())==item['sha256'],'Source drift')
    raw=(original/'working.sch').read_bytes()
    pcb=(original/'working.kicad_pcb').read_bytes()
    with TemporaryDirectory(dir=WORK) as tmp:
        d=Path(tmp)
        (d/'working.sch').write_bytes(sheet_copy(raw)[0])
        lib=conversion_cache(rec/'working-cache.kicad_sym',d/'comparison.kicad_sym')
        translated,refs=convert(d/'working.sch',lib)
    with TemporaryDirectory(dir=WORK) as tmp:
        sheet=Path(tmp)/'working.kicad_sch'
        sheet.write_text(translated,encoding='utf8')
        net=sheet.with_suffix('.xml')
        execute('sch','export','netlist','--format','kicadxml','-o',net,sheet)
        checked=compare(pcb,net,refs)
        require(only_marks(checked) and checked==proof,'Changed pin or mark evidence')
        path=base/'diagnostic'/sheet.name
        if path.exists():require(path.read_bytes()==sheet.read_bytes(),'Edited diagnostic')
        else:put(path,sheet.read_bytes())
        return dict(key=row['key'],status=row['status'],repo=row['repo'],source=row['path'],
                    schematic=path.relative_to(WORK).as_posix(),sha256=sha(path.read_bytes()),
                    pads=checked['unconnected_board_only'],nets=checked['nets'])


def main():
    rows=[]
    for row in load(WORK/'fiducial_review.json'):
        rows.append(inspect(row))
        if len(rows)%10==0:print(len(rows),'inspected',flush=True)
    put(WORK/'marks_checked.json',dict(utc=utc(),records=rows))
    lines=['# Unconnected fiducials','',
           'These boards have the same multi-pin nets as the schematic. The extra numbered pads have no assigned net. '
           'All remain in review. The diagnostic schematic uses existing library symbols.',
           '', '| Repository | Source | Nets | Extra pads | Files |','|---|---|---:|---:|---|']
    for r in rows:
        key=r['key']
        files=f'[Schematic]({key}/diagnostic/working.kicad_sch) · [PCB]({key}/original/working.kicad_pcb) · [Pads]({key}/original_recovered/comparison.json)'
        lines.append(f"| {r['repo']} | {r['source']} | {r['nets']} | {len(r['pads'])} | {files} |")
    put(WORK/'fiducial_review/README.md','\n'.join(lines)+'\n')
    print(len(rows),'verified with unconnected fiducials')


if __name__=='__main__':main()

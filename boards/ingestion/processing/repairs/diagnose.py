"""Read-only comparison of failed legacy sources. Never publish diagnostic outputs."""
from collections import defaultdict,Counter
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from xml.etree import ElementTree as ET
import os,json,re,shutil,time,traceback,sys,subprocess
if __name__=='__main__' and len(sys.argv)>1:
    sys.path.append(str(Path(__file__).resolve().parents[4]/'.venv/Lib/site-packages'))
from project_config import ROOT
from kicad_agents import kicad_sexpr as sx
from kicad_agents.work_queue import save_json,load_json
from boards.ingestion.legacy_schematic import working as legacy
from boards.ingestion.legacy_board.working import snapshot
from boards.definitions.sources.working import checksum
from boards.definitions.working import read

AREA=ROOT/'data_not_in_git/match_repairs'


def nets(xml,board):
    pcb=sx.parse(board.read_text('utf8'))
    signals=defaultdict(set)
    for fp in sx.children(pcb,'footprint'):
        ref=next(p[2] for p in sx.children(fp,'property') if p[1]=='Reference')
        for pad in sx.children(fp,'pad'):
            for net in sx.children(pad,'net'):
                if net[-1] and net[-1]!='0':
                    signals[str(net[-1])].add((str(ref),str(pad[1])))
    sch={n.get('name'):{(p.get('ref'),p.get('pin')) for p in n.findall('node')}
         for n in ET.parse(xml).findall('./nets/net')}
    def diff(a,b):
        other={tuple(sorted(g)) for g in b.values()}
        return {k:sorted(v) for k,v in a.items() if len(v)>1 and tuple(sorted(v)) not in other}
    return dict(sheet=diff(sch,signals),pcb=diff(signals,sch),
                sheet_groups=sum(len(g)>1 for g in sch.values()),pcb_groups=sum(len(g)>1 for g in signals.values()))


def geometry(path):
    import pcbnew,wx
    logger=wx.LogStderr()
    wx.Log.SetActiveTarget(logger)
    report={}
    start=path.parents[2]/'old.kicad_pcb'
    shutil.copyfile(path,start)
    a=pcbnew.LoadBoard(str(start))
    if a is None:raise ValueError('Failed to load')
    before=snapshot(a)
    report['geometry']={k:len(v) for k,v in before.items()}
    report['fp_edges']=Counter(item.GetShapeStr() for fp in a.GetFootprints() for item in fp.GraphicalItems() if item.GetLayerName()=='Edge.Cuts')
    if report['fp_edges']:
        outline=pcbnew.SHAPE_POLY_SET()
        report['closed']=a.GetBoardPolygonOutlines(outline,False)
        report['outlines']=outline.OutlineCount()
    dest=path.with_name('new.kicad_pcb')
    pcbnew.SaveBoard(str(dest),a)
    after=snapshot(pcbnew.LoadBoard(str(dest)))
    report['changed']=[k for k in before if before[k]!=after[k]]
    dest.replace(path)
    print(json.dumps(report))


def probe(row,report):
    cfg=ROOT/'config/part_details'/row['id']
    source=cfg/'original'
    manifest=read(source/'source_manifest.yaml')
    read(cfg/'working.yaml')
    with TemporaryDirectory(prefix='oomp-check-') as tmp:
        work=Path(tmp)/'publish/original_converted'
        work.mkdir(parents=True)
        for f in manifest['files']:
            p=source/f['path']
            if manifest.get('symbol_recovery') or (p.name.startswith('working') and p.parent==source):
                if not p.resolve().is_relative_to(source.resolve()):raise ValueError('Unexpected source path')
                if checksum(p)!=f['sha256']: raise ValueError('changed input')
                target=work/f['path']
                target.parent.mkdir(exist_ok=True,parents=True)
                shutil.copyfile(p,target)
        path=work/'working.kicad_pcb'
        if b'(module ' in path.read_bytes():
            p=subprocess.run([str(Path(sys.base_prefix)/'python.exe'),'-B','-m',__spec__.name,str(path)],
                capture_output=True,timeout=45,cwd=ROOT,creationflags=subprocess.CREATE_NO_WINDOW)
            if p.returncode:raise ValueError(str(p.returncode)+' '+p.stderr.decode(errors='replace')[-240:])
            report.update(json.loads(p.stdout))
        if not (work/'working.sch').exists():return
        paper=work/'working.sch'
        raw=paper.read_bytes()
        if 'Paper layout' in row['reason']:
            raw=re.sub(rb'(?m)^\$Descr (?:A3|A4|A|B|C|USLedger) (\d+) (\d+)(?: portrait)?(?=\r?$)',rb'$Descr User \1 \2',raw)
            paper.write_bytes(raw)
        original=legacy.validate_netlist
        def inspect(xml,refs,board):
            report['nets']=nets(xml,board)
            return original(xml,refs,board)
        with patch.object(legacy,'validate_netlist',inspect):
            report['verified']=legacy.upgrade(work,os.environ['KICAD_STABLE_CLI'],source/path.name,
                          recovery=cfg if manifest.get('symbol_recovery') else None)


def run():
    rows=load_json(AREA/'baseline.json')
    inventory=load_json(AREA/'source_inventory.json')
    selected=[r for r in rows if any(c in r['reason'] for c in (
        'Legacy netlist differs','No component or edge geometry','Paper layout','KiCad upgrade changed'))]
    selected.sort(key=lambda r:inventory[r['key']]['size'])
    counts=Counter()
    for i,r in enumerate(selected,1):
        out=AREA/'probe'/(r['key']+'.json')
        if out.is_file() and not any(x in load_json(out).get('error','') for x in ('ModuleNotFoundError','3221225477','aInferOutlineIfNecessary','[Errno 2]')):continue
        if not out.is_file() and '--retry-only' in sys.argv:continue
        t=time.monotonic()
        item=dict(key=r['key'],id=r['id'])
        try:
            probe(r,item)
        except Exception as exc:
            item.update(error=str(exc),stack=traceback.format_exc()[-700:])
        item['seconds']=round(time.monotonic()-t,2)
        save_json(out,item)
        counts[item.get('error','ok')[:65]]+=1
        if i%20==0 or i<5: print(i,len(selected),r['key'],counts.most_common(6),flush=True)
    print(counts.most_common(10))


if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]!='--retry-only':geometry(Path(sys.argv[1]))
    else:run()

"""Find a verified current workbook for every published board, including intake copies."""
from concurrent.futures import ThreadPoolExecutor
import os

from boards.functional_blocks.catalogue.ledger.working import put
from boards.ingestion.collect.catalogue import load
from .uncompress import AREA, ROOT, compressed, digest
from .working import GEN, SAFE_RUN


def discover(cfg):
    name = cfg.name
    board = ROOT/'parts'/name
    matches = board/'oomp_normalized/oomp/matches.json'
    if not matches.is_file():
        return {'id':name,'status':'no published match' if board.is_dir() else 'source only'}
    info = load(matches)
    row = dict(id=name,sha=info.get('analysis_sha256'),refs=len(info['references']),
               compressed=[],verified=None,status='missing analysis')
    for base in (ROOT, ROOT/'data_not_in_git/next_catalogue'):
        directory = base/'parts'/name/'data_not_in_git'
        candidates = [p for p in directory.glob('run-*/workbook/data/generated_data/project.json')
                      if SAFE_RUN.fullmatch(p.parents[3].name)]
        for p in sorted(candidates, key=lambda p:p.stat().st_mtime_ns,reverse=True):
            if not row['sha'] or digest(p)!=row['sha']:
                continue
            folder = p.parent
            if not (folder/'generated_manifest.json').exists():
                continue
            manifest = load(folder/'generated_manifest.json')
            row.update(verified=p.parents[3].name,staged=base!=ROOT,bytes=p.stat().st_size,
                       files=len(manifest.get('component_directories',manifest.get('component_files',{}))),
                       status='verified')
            break
        if not row['verified']:
            continue
        if os.name=='nt':
            for run in directory.glob('run-*'):
                if not SAFE_RUN.fullmatch(run.name):
                    continue
                if row['staged']:
                    files = (p for p in run.rglob('*') if p.is_file())
                else:
                    files = [run/GEN/'project.json',run/GEN/'project.yaml',run/'cache/workbook/extracted.json',
                             run/'workbook/data/kicad_file.kicad_pcb']
                for f in files:
                    if f.is_file() and compressed(f):
                        row['compressed'].append((str(f.relative_to(directory)),f.stat().st_size,None))
        break
    return row


def main():
    if (AREA/'plan.json').exists():
        raise SystemExit('A saved rollout already exists. Resume it with rollout.working.')
    with ThreadPoolExecutor(4) as pool:
        rows = list(pool.map(discover,sorted((ROOT/'config/part_details').glob('oomp_project_github_*'))))
    put(AREA/'inventory.json',rows)
    put(AREA/'plan.json',[r for r in rows if r.get('verified')])
    print(len(rows), 'definitions,',sum(bool(r.get('verified')) for r in rows),'verified workbooks')


if __name__=='__main__':
    main()

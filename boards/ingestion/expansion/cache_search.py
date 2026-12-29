"""Inspect pinned Git trees for old or renamed project symbol sources without checking out files."""
from .inventory import D,all_rows,receipt,put
from .acquire import tree,pinned_bytes,relative,quote
from .git_tree import obtain
from pathlib import PurePosixPath as P
import json,re,hashlib

def probe(v):
    repo,rev=v['repository'],v['revision_sha']
    pcb=P(v['path']).with_suffix('.kicad_pcb')
    base=tree(v)
    dest=D/'scope_review/library_trees'/repo/(rev+'.json')
    def relevant(n):
        return n.lower().endswith(('.lib','.sch','.kicad_sym','.kicad_sch','.kicad_pcb','sym-lib-table','.gitignore','.gitmodules','.lib.bak','.lib-bak','.pro'))
    if not dest.exists():obtain(repo,rev,dest,put,relevant,lambda n:False)
    meta=json.loads(dest.read_bytes())
    files=meta['files']
    sch=str(pcb.with_suffix('.sch'))
    if (meta['repo']!=repo or meta['commit']!=rev or
        any(files[n][0]!=base[n][0] for n in (str(pcb),sch))):raise ValueError('Pin changed')
    def get(name,limit):
        relative(name)
        return pinned_bytes(f'https://raw.githubusercontent.com/{repo}/{rev}/'+quote(name),*files[name],limit)
    original=get(sch,8*1024**2)
    text=original.decode('utf-8-sig','replace')
    if not text.startswith('EESchema Schematic File Version'):raise ValueError('Different schematic format')
    libraries=[n for n in files if n.lower().endswith(('.lib','.lib.bak','.lib-bak','.kicad_sym'))]
    same=[n for n in libraries if P(n).parent==pcb.parent]
    used=sorted(set(re.findall(r'(?m)^L\s+(\S+)\s+',text)))
    if not used:raise ValueError('No component identities')
    exact=str(pcb.with_name(pcb.stem+'-cache.lib'))
    report=dict(key=v['key'],repo=repo,rev=rev,pcb=str(pcb),expected=exact,exists=exact in files,
        root=meta['evidence']['root'],schematic_sha256=hashlib.sha256(original).hexdigest(),
        libraries=libraries,adjacent=same,used=used,ignored=[],evidence=[],errors=[])
    for n in files:
        if P(n).name=='.gitignore' and P(n).parent in pcb.parents:
            try:
                lines=get(n,131072).decode('utf8','replace').splitlines()
                report['ignored'].extend([n,s.strip()] for s in lines if not s.lstrip().startswith('#') and re.search(r'cache|\.lib\b',s,re.I))
            except Exception as e:report['errors'].append([n,str(e)])
    put(D/'scope_review/libraries'/(v['key']+'.json'),report)
    return report

def run():
    all_rows_cached=all_rows()
    for p in sorted((D/'maintenance/fetch_review').glob('*.json')):
        check=json.loads(p.read_bytes())
        v=all_rows_cached[check['i']-1]
        if v['key']!=check['key'] or v['revision_sha']!=check['revision']:raise ValueError('Inventory changed')
        if (D/'scope_review/libraries'/p.name).exists():continue
        try:
            x=probe(v)
            print(check['i'],x['exists'],len(x['libraries']),len(x['adjacent']),len(x['ignored']),flush=True)
        except Exception as e:print(check['i'],'review',str(e)[:172],flush=True)
if __name__=='__main__':
    run()


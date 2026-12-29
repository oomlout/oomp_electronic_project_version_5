"""Isolate CAD blockers in the pinned intake inventory. Never execute downstream CAD or scripts."""
from collections import Counter
from .inventory import D,all_rows,receipt,put
from .acquire import tree,relative,quote,pinned_bytes,request,FULL
from pathlib import PurePosixPath as P
import re,json,hashlib

def probe(v):
    error=v.get('error','')
    root=relative(v['path'])
    pcb=root if root.suffix=='.brd' else root.with_suffix('.kicad_pcb')
    rows=tree(v)
    if v.get('blob') and rows[v['path']][0]!=v['blob']:raise ValueError('Blob changed')
    out=dict(key=v['key'],rank=v['rank'],repo=v['repository'],rev=v['revision_sha'],pcb=str(pcb),error=error,files=[])
    def get(n):
        name=str(n)
        relative(name)
        blob,size=rows[name]
        if not FULL.fullmatch(blob):raise ValueError('Invalid blob')
        url=f"https://raw.githubusercontent.com/{v['repository']}/{v['revision_sha']}/"+quote(name)
        raw=request(url,8388608)
        got=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
        out['files'].append(dict(path=name,blob=blob,received=got,size=len(raw),sha256=hashlib.sha256(raw).hexdigest()))
        if got!=blob or (size is not None and size!=len(raw)):raise ValueError('Git mismatch')
        return raw
    if error.startswith('Review legacy hierarchy'):
        name=pcb.with_suffix('.sch')
        data=get(name)
        out['header']=data.splitlines()[0].decode('utf8','replace')[:86]
        out['subsheet']=data.count(b'$Sheet')
        out['cache']=str(pcb.with_name(pcb.stem+'-cache.lib')) in rows
        out['sheet']=[s.decode('utf8','replace')[:80] for s in data.splitlines() if s.startswith(b'Sheet ')][:2]
        out['reason']='hierarchy' if out['subsheet'] else 'legacy format'
    elif error.startswith('Git blob mismatch '):
        name=error.removeprefix('Git blob mismatch ')
        try:raw=get(name)
        except ValueError:out['reason']='blob disagreement'
        else:out['reason']='empty file' if not raw else 'recovered blob'
    elif (error.startswith('Library missing at pinned revision ') or error in (
            'Library does not use project-relative paths','Unsupported local library','Review library plugin')
            or error.startswith('Review file budget ') and error.endswith('.kicad_mod')):
        names=[n for n in rows if P(n).parent==pcb.parent and P(n).name in ('fp-lib-table','sym-lib-table')]
        if not names:return None
        for n in names:get(n)
        out['reason']='unresolved library table'
    elif error.startswith('Review non-local library table '):
        name=error.removeprefix('Review non-local library table ')
        text=get(name).decode('utf-8-sig','replace')
        out['absolute']=len(re.findall(r'(?i)(?:https?|file|git)://|\\\\|[a-z]:[/\\]',text))
        out['table']=P(name).name
        out['reason']='external library table'
    elif error.startswith('Review alternate'):
        out['same_folder']=[n for n in rows if P(n).parent==pcb.parent and n.endswith(('.sch','.kicad_sch','.pro','.kicad_pro'))][:20]
        out['reason']='other sheets' if any(n.endswith(('.sch','.kicad_sch')) for n in out['same_folder']) else 'no adjacent schematic'
    elif error=='Conflicting staged identity or links' or error.startswith('Check duplicate'):
        out['reason']='identity'
        out['layout_blob']=rows[str(pcb)][0]
    elif error.startswith('Missing pinned legacy symbol cache'):
        out['reason']='missing cache'
        out['layout_blob']=rows[str(pcb)][0]
        out['cache_in_tree']=str(pcb.with_name(pcb.stem+'-cache.lib')) in rows
    else:return None
    return out

def run():
    folder=D/'technical_holds'
    counts=Counter()
    for raw in all_rows():
        v=receipt(raw)
        if v.get('decision')!='hold':continue
        dest=folder/(v['key']+'.json')
        if dest.exists():
            old=json.loads(dest.read_bytes())
            if old['rev']==v['revision_sha'] and old['error']==v['error']:
                counts[old['reason']]+=1
                continue
        try:
            out=probe(v)
            if not out:continue
            put(dest,out)
            counts[out['reason']]+=1
            if out['files']:print(v['rank'],out['reason'],flush=True)
        except Exception as e:print(v['rank'],'review',str(e)[:104],flush=True)
    print(counts,flush=True)
if __name__=='__main__':run()


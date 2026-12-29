"""Recover overlooked notice filenames and design-specific CAD credits from pinned commits."""
from .inventory import ROOT,D,all_rows,receipt,put
from .acquire import pinned_bytes,relative,tree,quote
from .git_tree import obtain
from .scope_scan import extract
from pathlib import PurePosixPath as P
from hashlib import sha256
import re,json

def possible(name):
    p=P(name)
    if p.suffix.lower() not in ('','.md','.txt','.rst','.html','.org','.adoc','.markdown','.mdown','.xml','.yaml','.yml','.rtf'):return False
    return bool(re.search(r'licen[cs]|copying|copyright|read[_ -]?me|notice|attribution|spdx|cc[-_]?by|cern[-_ ]?ohl|hardware|tapr|oshw|permission|legal|changes|contrib|^authors',p.name,re.I)
                or any(s.lower() in ('licenses','licences','legal','copyright') for s in p.parts[:-1]))

def scan(v,include_cad):
    repo,rev=v['repository'],v['revision_sha']
    k=v['key']
    basic=tree(v)
    pcb=v['path']
    if pcb not in basic or (v.get('blob') and basic[pcb][0]!=v['blob']):raise ValueError('CAD pin drift')
    directory=D/'scope_review'
    meta=directory/'trees'/repo/(rev+'.json')
    if not meta.exists():
        obtain(repo,rev,meta,put,lambda name:possible(name) or name.endswith(('.kicad_pcb','.brd')),lambda n:False)
    doc=json.loads(meta.read_bytes())
    if doc['repo']!=repo or doc['commit']!=rev or basic[pcb][0]!=doc['files'][pcb][0]:raise ValueError('Notice tree drift')
    parent=P(pcb).parent
    roots={parent,*parent.parents}
    extra=[]
    for name in doc['files']:
        p=P(name)
        if not possible(name):continue
        if p.parent in roots or (p.parent.parent in roots and p.parent.name.lower() in ('legal','license','licence','licenses','licences','docs','doc','documentation','hardware','copyright')):
            extra.append(name)
    report=dict(repo=repo,commit=rev,key=k,design=pcb,notice_paths=extra,observations=[],errors=[])
    if len(extra)>18:raise ValueError('Review notice list '+str(len(extra)))
    paths=[(n,doc['files'][n],'docs') for n in extra]
    if include_cad:
        for ext in (('.sch','.brd') if pcb.endswith('.brd') else ('.kicad_sch','.sch','.kicad_pcb')):
            n=P(pcb).with_suffix(ext).as_posix()
            if n in basic:paths.append((n,basic[n],'cad'))
    for n,(blob,size),kind in paths:
        relative(n)
        url=f'https://raw.githubusercontent.com/{repo}/{rev}/'+quote(n)
        dest=directory/'docs'/blob
        try:
            raw=pinned_bytes(url,blob,size,8388608 if kind=='cad' else 524288,dest if dest.is_file() else None)
            if kind=='docs' and not dest.exists():put(dest,raw)
            text=raw.decode('utf-8-sig','replace')
            report['observations'].append(dict(file=n,kind=kind,url=url,sha256=sha256(raw).hexdigest(),blob=blob,lines=extract(text,kind)))
        except Exception as e:report['errors'].append([n,str(e)])
    return report


def supplemental(v,basic):
    """Merge reviewed ancestor notice names only. Never replace any original tree entry."""
    repo,rev=v['repository'],v['revision_sha']
    from .acquire import notice_files
    doc=json.loads((D/'scope_review/trees'/repo/(rev+'.json')).read_bytes())
    pcb=v['path']
    if doc['repo']!=repo or doc['commit']!=rev or basic[pcb][0]!=doc['files'][pcb][0]:
        raise ValueError('Notice tree drift')
    out=basic.copy()
    for name in notice_files(doc['files'],P(pcb).parent):
        info=doc['files'][name]
        if out.setdefault(name,info)[0]!=info[0]:raise ValueError('Notice blob conflict')
    return out

def run():
    for i,row in enumerate(all_rows(),1):
        if i>581:break
        v=receipt(row)
        missing=v.get('error')=='No upstream notices in design ancestry'
        if not (missing or (v.get('decision')=='hold' and v['repository'].lower().startswith('freetronics/') and 'licen' in v.get('error','').lower())):continue
        dest=D/'scope_review/deeper'/(v['key']+'.json')
        if dest.is_file():continue
        try:
            result=scan(v,missing)
            put(dest,dict(result,i=i))
            print(i,','.join(result['notice_paths'])[:122],len(result['errors']),flush=True)
        except Exception as error:print(i,'review',str(error)[:175],flush=True)

if __name__=='__main__':run()


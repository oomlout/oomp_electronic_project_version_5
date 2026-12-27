"""Index physical header roles without assigning a new part ID or touching reviewed input evidence."""
from collections import Counter,defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from functools import lru_cache
import os
from ...ledger.working import (D,HERE,ROOT,base,current,inventory,cache_states,load,read,
    put,digest,hash_object,check,lock)
from ..working import describe,TITLES
from ...ledger.working import local_view

NAV=ROOT/'navigation/functional_block/connector/header'
MANIFEST=D/'headers/manifest.json'


def rel(src,dst):
    return os.path.relpath(dst,src.parent).replace('\\','/')


def cell(text):
    return str(text or '—').replace('|','&#124;').replace('<','&lt;').replace('>','&gt;').replace('\n',' ')


def fragment(short,block,pilot=False):
    return (short+'/' if pilot else '')+block


def details(data,records,pilot=False):
    lines=['# '+data['title']+' · header functions','',
        '[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)','',
        'Types describe the signals available here. The package and circuit design retain their original IDs. '
        'A connection in CAD does not confirm assembly or a working interface.','']
    if data.get('issues'):
        lines+=['**Partial CAD evidence.** '+cell(' · '.join(data['issues'])),'']
    for x in records:
        lines += [f"## {x['ref']} · {x['purpose']}",'',x['description'],'',
            f"[Highlight {x['block']}](functional_blocks.html#{fragment(data['short'],x['block'],pilot)}) · Physical role `{x['physical_path']}`",'',
            '| Contact | Net | Other contacts on the net |','|---|---|---|']
        for a in x['assignments']:
            peers=', '.join(f"{cell(r)}.{cell(n)}"+(' ('+cell(name)+')' if name and str(n)!=name else '')
                for r,n,name in a['peers'][:12])
            if len(a['peers'])>12:
                peers+=f" and {len(a['peers'])-12} more in the pin evidence"
            lines.append(f"| {cell(a['pin'])} | {cell(a['net'])} | {peers or '—'} |")
        lines.append('')
    return '\n'.join(lines).replace('](functional_blocks.html',']('+local_view(data['short']))


def compact(records):
    return [{k:x[k] for k in ('block','ref','types','purpose','description','inference')} for x in records]


def recipe():
    files=[HERE/'headers/working.py',Path(__file__),HERE/'rails/working.py',HERE/'headers/overrides.yaml']
    return hash_object([digest(f) for f in files if f.exists()])


def write_protected(file,content,previous):
    if file.exists():
        old=digest(file)
        check(old==previous or old==hash_object(content) or
              isinstance(content,str) and file.read_bytes()==content.encode(),'preserve manual header file '+str(file))
    return put(file,content)


def build(rows,baseline,waves=None):
    old=load(MANIFEST) if MANIFEST.exists() else {}
    records=dict(old)
    version=recipe()
    eligible=baseline+[r for r in rows if current(r).get('rendered') and current(r)['status']!='blocked']
    def produce(row):
        key=row['short']
        folder=base(row)
        analysis=folder/'analysis/functional_blocks.yaml'
        source=digest(analysis)
        previous=old.get(key,{})
        if previous.get('source')==source and previous.get('recipe')==version and all(
                (ROOT/f).exists() and digest(ROOT/f)==sha for f,sha in previous.get('files',{}).items()):
            return key,previous
        data=read(analysis) if 'wave' not in row else load(analysis)
        check(row['project_id']==data['project_id'],'header identity')
        output=describe(data)
        if 'header_functions' in data:
            check(output==data['header_functions'],'embedded header labels changed '+key)
        result=dict(project_id=row['project_id'],title=data['title'],source=source,recipe=version,partial=bool(data.get('issues')),
                    items=compact(output),files={})
        if output:
            dest=folder/'analysis/header_functions.yaml'
            view=folder/'presentation/header_functions.md'
            for fp,value in [(dest,dict(project_id=row['project_id'],source_sha256=source,headers=output)),
                             (view,details(data,output,"wave" not in row))]:
                f=fp.relative_to(ROOT).as_posix()
                result['files'][f]=write_protected(fp,value,previous.get('files',{}).get(f))
        return key,result
    selected=[r for r in eligible if not waves or r.get('wave','pilot') in waves or r['short'] in waves]
    with ThreadPoolExecutor(max_workers=3) as workers:
        for key,result in workers.map(produce,selected):
            records[key]=result
    put(MANIFEST,records)
    original={r["short"] for r in baseline}
    groups=defaultdict(list)
    for k,data in records.items():
        for x in data['items']:
            for t in x['types']:
                groups[t].append((k,data,x))
    index=NAV/'BY_FUNCTION.md'
    lines=['# Headers by function','',
        'Choose a signal or purpose to find a board. A shared header can carry several interfaces. '
        'Each example links to a pin table and to the corresponding block on the board.','',
        '[Physical header designs](README.md) · [Review status]('+rel(index,D/'dashboard.md')+')','',
        '| Purpose | Boards | Header records |','|---|---:|---:|']
    for t,hits in sorted(groups.items(),key=lambda x:(-len(x[1]),x[0])):
        file=NAV/'by_function'/(t+'.md')
        title={'clock':'Clock signals','motor':'Motor connections','pmod':'PMOD expansion',
               'clock_data':'Clock and data','current':'Current path','two_wire_serial':'Two-wire serial'}.get(
                t,TITLES.get(t,t.replace('_',' ').capitalize()))
        lines.append(f"| [{title}]({rel(index,file)}) | {len(set(k for k,_,_ in hits))} | {len(hits)} |")
        page=['# '+title,'','[All header functions](../BY_FUNCTION.md)','',
              '| Board | Header | Signal access | Diagram |','|---|---|---|---|']
        for k,d,x in hits:
            folder=ROOT/'parts'/d['project_id']
            pres=folder/'oomp_normalized/presentation'
            href=rel(file,pres/'header_functions.md')
            view=rel(file,pres/local_view(k))+'#'+fragment(k,x['block'],k in original)
            qualifier=' (partial)' if d.get('partial') else ''
            page.append(f"| [{cell(d['title'])} · {k}{qualifier}]({rel(file,folder/'README.md')}) | [{cell(x['ref'])}]({href}) | {cell(x['description'])} | [{x['block']}]({view}) |")
        put(file,'\n'.join(page)+'\n')
    put(index,'\n'.join(lines)+'\n')
    print('Boards with headers',sum(bool(d['items']) for d in records.values()),'records',
          sum(len(d['items']) for d in records.values()),'types',len(groups),'unresolved',len(groups['unresolved']))


if __name__=='__main__':
    import sys
    rows,baseline,_=inventory()
    with lock():
        cache_states()
        build(rows,baseline,sys.argv[1:])

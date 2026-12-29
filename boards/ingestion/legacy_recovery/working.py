"""Collect and index legacy KiCad library candidates, separate from all original CAD."""
import argparse
from collections import Counter,defaultdict
import hashlib
from pathlib import PurePosixPath as P
import re
import sqlite3

from boards.functional_blocks.catalogue.ledger.working import put
from boards.ingestion.collect.catalogue import SITE, load, require, relative
from boards.ingestion.collect.fetch import blob_id
from .requirements import BASE,read_all
from .download import pins,download,members


def definitions(data):
    text=data.decode('utf-8-sig',errors='surrogateescape')
    require(text.startswith('EESchema-LIBRARY Version ') or text.splitlines()[:1]==['EESCHEMA-LIB Version 2.0'],
            'Unsupported library format')
    current=None
    for line in text.splitlines():
        fields=line.split()
        if not fields:continue
        if fields[0]=='DEF':
            require(current is None,'Nested definition')
            current=[line]
            name=fields[1].lstrip('~')
            aliases=[]
        elif fields[0]=='ENDDEF':
            require(current is not None,'Unexpected ENDDEF')
            current.append(line)
            digest=hashlib.sha256('\n'.join(current).encode('utf8','surrogateescape')).hexdigest()
            for key in dict.fromkeys([name,*aliases]):
                require('\ufffd' not in key and not re.search(r'[\udc80-\udcff]',key),'Undecodable symbol name')
                yield key,name,digest
            current=None
        elif current is not None:
            current.append(line)
            if fields[0]=='ALIAS':aliases.extend(fields[1:])
    require(current is None,'Truncated symbol')


def candidates(identifier,libs,lookup):
    library,sep,name=identifier.partition(':')
    if sep:
        return lookup.get((library,name),set())
    return set().union(*(lookup.get((lib,identifier),set()) for lib in libs))


def inventory():
    BASE.mkdir(parents=True,exist_ok=True)
    dest=BASE/'symbols.sqlite'
    db=sqlite3.connect(dest)
    try:
        db.executescript('''BEGIN;
            DROP TABLE IF EXISTS sources;
            DROP TABLE IF EXISTS symbols;
            CREATE TABLE sources(label,repo,revision,path,library,blob,sha256,url,PRIMARY KEY(label,path));
            CREATE TABLE symbols(blob,name,parent,definition);
            CREATE INDEX by_name ON symbols(name,blob);
            CREATE INDEX by_object ON sources(blob);
        ''')
        parsed={}
        errors=[]
        summary={}
        for label,repo,rev,folder in pins():
            m=load(BASE/'manifests'/(label+'.json'))
            require((m['label'],m['repo'],m['revision'],m['folder'])==(label,repo,rev,folder),'Source pin drift')
            require((BASE/'trees'/(rev+'.json')).exists(),'Missing local tree')
            wanted=members(repo,rev,folder)
            require({n:f['blob'] for n,f in m['files'].items()}=={n:v[0] for n,v in wanted.items()},'Tree mismatch')
            stats=Counter()
            for n,item in m['files'].items():
                relative(n)
                blob=item['blob']
                require(re.fullmatch(r'[a-f0-9]{40}',blob),'Bad object path')
                raw=(BASE/'objects'/blob).read_bytes()
                require(blob_id(raw)==blob and hashlib.sha256(raw).hexdigest()==item['sha256'],'Source hash mismatch')
                copy=BASE/'libraries'/label/n
                if copy.exists():require(copy.read_bytes()==raw,'Edited library copy '+str(copy))
                else:put(copy,raw)
                stats['bytes']+=len(raw)
                if not n.lower().endswith('.lib'):continue
                stats['libraries']+=1
                if blob not in parsed:
                    try:
                        records=list(definitions(raw))
                    except ValueError as exc:
                        errors.append([label,n,str(exc)])
                        continue
                    parsed[blob]=records
                    db.executemany('insert into symbols values(?,?,?,?)',((blob,*row) for row in records))
                stats['names']+=len(parsed[blob])
                db.execute('insert into sources values(?,?,?,?,?,?,?,?)',
                    (label,repo,rev,n,P(n).stem,blob,item['sha256'],item['url']))
            summary[label]=stats
        counts=dict(snapshots=len(summary),libraries=sum(s['libraries'] for s in summary.values()),
                    unique_files=len(parsed),definitions=db.execute('select count(distinct definition) from symbols').fetchone()[0],
                    names=db.execute('select count(distinct name) from symbols').fetchone()[0])
        require(not errors,'Unindexed libraries '+str(errors[:5]))
        db.commit()
    finally:
        db.close()
    put(BASE/'summary.json',dict(**counts,by_snapshot=summary,errors=errors))
    print(counts,'warnings',errors[:10])


def assess():
    """Check names at the root only. Never treat a name match as a recovered cache."""
    stock=defaultdict(set)
    combined=defaultdict(set)
    with sqlite3.connect((BASE/'symbols.sqlite').as_uri()+'?mode=ro',uri=True) as db:
        for label,library,name,digest in db.execute('select label,library,name,definition from sources join symbols using(blob)'):
            combined[library,name].add(digest)
            if label.startswith('kicad-'):stock[library,name].add(digest)
    results=[]
    by_lib=Counter()
    for row in load(SITE/'ledger.json').values():
        if row.get('repair_group')!='Legacy symbol cache':continue
        x=load(BASE/'requests'/(row['key']+'.json'))
        require(x['revision']==row['revision'] and x['key']==row['key'] and x['repo']==row['repo']
                and x['path']==str(P(row['path']).with_suffix('.sch')),'Stale requirement list')
        res={k:x[k] for k in ['key','repo','revision','path']}
        results.append(res)
        if 'error' in x:res.update(status='read error',reason=x['error']);continue
        if x['children']:res.update(status='hierarchy');continue
        if not x['used']:res.update(status='no root symbol records');continue
        missing=[]
        extra=[]
        variants=[]
        for ident in x['used']:
            hits=candidates(ident,x['libraries'],combined)
            if not hits:missing.append(ident)
            if len(hits)>1:variants.append(ident)
            if hits and not candidates(ident,x['libraries'],stock):
                extra.append(ident)
                by_lib.update({lib for lib in ([ident.split(':')[0]] if ':' in ident else x['libraries'])
                               if (lib,ident.split(':')[-1]) in combined})
        status='missing names' if missing else 'with vendor' if extra else 'stock'
        res.update(status=status,identifiers=len(x['used']),missing=missing,added_by_vendor=extra,
                   multiple_definitions=variants,unqualified=sum(':' not in name for name in x['used']))
    stats=dict(counts=Counter(x['status'] for x in results),vendor_hits=sum(bool(x.get('added_by_vendor')) for x in results),
               ambiguous_full=sum(bool(x.get('multiple_definitions')) and x['status'] in ('stock','with vendor') for x in results),
               by_library=dict(by_lib.most_common()))
    put(BASE/'coverage.json',dict(**stats,scope='Root name candidates only. No cache reconstructed or approved.',boards=results))
    print(stats['counts'],'vendor helps',stats['vendor_hits'],'multiple definitions',stats['ambiguous_full'])
    summary=load(BASE/'summary.json')
    stats_counts=stats['counts']
    lines=['# Historical KiCad symbol libraries','',
           f"{summary['names']:,} distinct names and aliases across {summary['snapshots']} pinned snapshots.",
           '', '[Library files](libraries/) · [Symbol index](symbols.sqlite) · [Hashes and sources](manifests/) · [Board results](coverage.json)',
           '', '## Root schematic checks','',
           f"Of {len(results)} cache deferrals, {stats_counts['stock']} have candidate names for every root symbol from KiCad alone. "
           f"Vendor and project libraries cover another {stats_counts['with vendor']}. "
           f"{stats['ambiguous_full']} of these sheets have at least one name with different historical definitions.",
           '', 'These are possible inputs for recovery. Pin positions, connectivity, library precedence and symbol editions still need checking. No original was replaced.',
           '', '| Outcome | Sheets |','|---|---:|',
           *[f'| {k} | {v} |' for k,v in stats_counts.items()],
           '', '## Sources','', '| Local snapshot | Library files | Upstream revision |','|---|---:|---|']
    for label,repo,rev,_ in pins():
        lines.append(f"| [{label}](libraries/{label}/) | {summary['by_snapshot'][label]['libraries']} | [{repo} @ {rev[:9]}](https://github.com/{repo}/tree/{rev}) |")
    lines.extend(['','## Local lookup','',
                  'Join the two SQLite tables by Git blob ID to keep every candidate tied to its source. An alias points to the original symbol through the parent column.',
                  '', '~~~sql','SELECT label, path, name, parent, definition, url',
                  'FROM sources JOIN symbols USING (blob)',
                  "WHERE library = 'tinkerforge' AND name = 'CAT24C'",'ORDER BY label, path', '~~~',
                  '', 'Rebuild the index from saved files at the project root with this command.',
                  '',r'    .\.venv\Scripts\python.exe -B -m boards.ingestion.legacy_recovery.working --offline'])
    put(BASE/'README.md','\n'.join(lines)+'\n')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--offline',action='store_true',help='Rebuild from local objects and sheet inventories')
    args=parser.parse_args()
    if not args.offline:
        download()
        read_all()
    inventory()
    assess()


if __name__=='__main__':
    main()

"""Build and query the discovery index. No source or design is ever rewritten."""
from collections import Counter,defaultdict
from pathlib import Path,PurePosixPath as P
import argparse
import json
import os
import sqlite3

from .index import DB,OUT,BASE,ROOT,load,put,sha,entries,local_index,catalogue_source,require
from .upstream import collect


def augment():
    local=load(OUT/'local.json')
    failures=[]
    con=sqlite3.connect(DB)
    con.execute('BEGIN')
    con.execute("DELETE FROM symbols WHERE source IN (SELECT id FROM sources WHERE kind IN ('upstream','installed'))")
    con.execute("DELETE FROM sources WHERE kind IN ('upstream','installed')")
    def insert(kind,owner,repo,pin,path,url,digest,records):
        idx=con.execute('INSERT INTO sources VALUES(NULL,?,?,?,?,?,?,?)',
                        (kind,owner,repo,pin,str(path),url,digest)).lastrowid
        con.executemany('INSERT INTO symbols VALUES (?,?,?,?,?,?,?)',
            ((idx,ident,ident.split(':',1)[-1],parent,d,start,end)for ident,parent,d,start,end in records))
    # Recheck any incomplete source files using their original manifest.
    for manifest in sorted({Path(f).parent/'source_manifest.yaml' for f,_ in local['errors']}):
        rows,errors=catalogue_source(manifest)
        failures.extend(errors)
        for row in rows:
            if not con.execute('SELECT 1 FROM sources WHERE path=?',(row[4],)).fetchone():insert(*row)
    visited=set()
    for file in ('upstream.json','history.json'):
        if not (OUT/file).exists():continue
        for x in load(OUT/file):
            if 'path' not in x or not x['name'].endswith('.lib') or x['url'] in visited:continue
            visited.add(x['url'])
            p=OUT/'downloads'/x['path']
            require(x['path']==sha(x['url'].encode()),'Bad download key')
            raw=p.read_bytes()
            require(sha(raw)==x['sha256'],'Changed upstream library')
            try:records=entries(raw,'legacy')
            except ValueError as e:
                failures.append([x['url'],str(e)])
                continue
            lib=P(x['name']).stem
            insert('upstream',lib,x['repo'],x['pin'],p,x['url'],x['sha256'],
                   [(lib+':'+i,b,h,s,e) for i,b,h,s,e in records])
    for version in ('4.0.7','5.1.12'):
        folder=Path(os.environ['LOCALAPPDATA'])/'Programs/KiCad-Legacy'/version/'share/kicad/library'
        for p in sorted(folder.glob('*.lib')):
            raw=p.read_bytes()
            insert('installed',version,'KiCad',version,p,'',sha(raw),
                   [(p.stem+':'+i,b,h,s,e) for i,b,h,s,e in entries(raw,'legacy')])
    con.commit()
    require(con.execute('PRAGMA integrity_check').fetchone()[0]=='ok','Broken lookup')
    counts={kind:dict(files=files,records=records)for kind,files,records in con.execute(
         'SELECT kind,count(distinct id),count(identifier) FROM sources LEFT JOIN symbols ON sources.id=symbols.source GROUP BY kind')}
    con.close()
    put(OUT/'verification.json',dict(counts=counts,errors=failures))
    print(counts,'errors',len(failures),failures[:2])


def assess():
    """Rank documentary evidence only. Never select a replacement."""
    con=sqlite3.connect(DB.as_uri()+'?mode=ro',uri=True)
    con.row_factory=sqlite3.Row
    boards=[x for x in load(BASE/'coverage.json')['boards'] if x.get('missing')]
    candidates=[]
    totals=Counter()
    tally=Counter()
    for board in boards:
        out={key:board[key] for key in ['key','repo','revision','path']}
        out['leads']={}
        for ident in board['missing']:
            lib,sep,key=ident.partition(':')
            if not sep:key=ident
            # No package or part-number guessing and no substring matching.
            sql="""SELECT kind,owner,repository,revision,path,url,sha256,identifier,digest,start,stop
             FROM symbols JOIN sources ON symbols.source=sources.id
             WHERE identifier IN (?,?) OR name=? OR value=?"""
            leads=[]
            seen=set()
            for r in con.execute(sql,(ident,ident.replace(':','_'),key,key)):
                actual=r['identifier']
                same_repo=r['repository'].lower().removeprefix('https://github.com/').removesuffix('.git')==board['repo'].lower()
                scoped=actual==ident or (r['kind']=='legacy' and actual==ident.replace(':','_'))
                same_name=actual.split(':',1)[-1]==key
                if scoped and same_repo and r['revision']==board['revision']:rank=0
                elif scoped and same_repo:rank=1
                elif scoped:rank=2
                elif same_repo and same_name:rank=3
                elif same_name and sep and actual.split(':')[0].endswith('_'+lib):rank=4
                elif same_name:rank=5
                elif r['kind']=='oomp' and len(key)>=4:rank=6
                else:continue
                leads.append(dict(r,rank=rank))
            top=[]
            for lead in sorted(leads,key=lambda r:(r['rank'],r['identifier'],r['path'])):
                if lead['digest'] in seen:continue
                seen.add(lead['digest'])
                if len(top)<5:top.append(lead)
            out['leads'][ident]=dict(distinct=len(seen),examples=top)
            tally[ident]+=1
        ranks=[min((lead['rank'] for lead in item['examples']),default=7)for item in out['leads'].values()]
        out['status']=('same pinned repository' if max(ranks)==0 else 'exact identifier elsewhere' if max(ranks)<=2 else
                       'name or value leads only' if max(ranks)<7 else 'partial' if min(ranks)<7 else 'no leads')
        totals[out['status']]+=1
        candidates.append(out)
    con.close()
    put(OUT/'leads.json',dict(scope='Remaining root symbol names only. No candidate is approved. Up to five distinct examples per missing name.',
        ranks=['exact name, same repository and commit','exact name, same repository','exact name elsewhere',
               'other library, same repository','possible renamed library','same short name only','OOMP value only'],
        counts=totals,boards=candidates))
    put(OUT/'priority.json',[dict(name=n,boards=count,missing_from=[b['key'] for b in candidates if n in b['leads']],
        no_leads=sum(not b['leads'][n]['examples'] for b in candidates if n in b['leads'])) for n,count in tally.most_common()])
    print('Lead counts',totals)
    summary=load(OUT/'verification.json')
    leads={n for b in candidates for n,x in b['leads'].items() if x['distinct']}
    lines=['# Legacy symbol search','',
           f"Found leads for {len(leads)} of {len(tally)} distinct unresolved symbol names across {len(boards)} root schematics.",
           '', 'The results cover the 240 root sheets with missing names in the [previous scan](../coverage.json). '
           'A source hit identifies a possible definition. No symbol, cache or circuit has been reconstructed or electrically verified.',
           '', '[Board evidence](leads.json) · [Missing names](priority.json) · [SQLite lookup](lookup.sqlite) · [File checks](verification.json)',
           '', '| Evidence for previously missing names | Boards |','|---|---:|']
    for key,desc in [('same pinned repository','Every name found at the board revision'),
                     ('exact identifier elsewhere','Every name found, including other revisions or repositories'),
                     ('name or value leads only','All names have leads, at least one needs a library or value check'),
                     ('partial','Only some names have leads'),('no leads','No leads')]:
        lines.append(f'| {desc} | {totals[key]} |')
    lines+=['','## Index sources','','| Source | Files | Entries |','|---|---:|---:|']
    for kind,stats in summary['counts'].items():
        lines.append(f"| {kind} | {stats['files']:,} | {stats['records']:,} |")
    lines+=['','Entries include aliases and repeated definitions across sources. A blank revision means that the source is identified by its local file hash. '
            'The five highest-ranked distinct examples for each name are in the board evidence. Use the database to see all definitions.',
            '', '## Look up a symbol','', 'Run from the checkout root with a full symbol identifier or its short name.','',
            r'    .\.venv\Scripts\python.exe -B -m boards.ingestion.legacy_recovery.universal.working --find "Eurorack_Synth:Power_2x5"',
            '', 'Omit the search option to rebuild the local index. Add `--fetch` to retrieve the saved GitHub search hits.',
            '', '## Upstream evidence','', '[Code search](github_search.json) · [Library files and tables](upstream.json) · [Commit searches](commits.json) · [Historical copies](history.json)']
    put(OUT/'README.md','\n'.join(lines)+'\n')


def find(name):
    with sqlite3.connect(DB.as_uri()+'?mode=ro',uri=True) as db:
        db.row_factory=sqlite3.Row
        for row in db.execute("""SELECT kind,identifier,repository,revision,path,url,digest,start,stop
            FROM symbols JOIN sources ON source=id
            WHERE identifier IN (?,?) OR name=? OR value=?
            ORDER BY identifier=? DESC,kind,identifier,path""",(name,name.replace(':','_'),name,name,name)):
            print(json.dumps(dict(row)))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--find',help='Search the saved index without changing it')
    p.add_argument('--reuse-local',action='store_true',help='Use the previous local scan for this same inventory')
    p.add_argument('--fetch',action='store_true',help='Retrieve pinned GitHub hits saved in github_search.json')
    args=p.parse_args()
    if args.find:return find(args.find)
    if args.fetch:collect()
    if not args.reuse_local:local_index()
    augment()
    assess()


if __name__=='__main__':
    main()

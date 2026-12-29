"""Read-only symbol discovery. Index existing definitions without producing any CAD."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import hashlib
import re
import sqlite3

from boards.functional_blocks.catalogue.ledger.working import put
from boards.ingestion.collect.catalogue import ROOT, CONFIG, read, checked, require, load
from ..requirements import BASE
from ..working import definitions

OUT=BASE/'universal'
DB=OUT/'lookup.sqlite'
TOKEN=re.compile(rb'"(?:[^"\\]++|\\.)*"|;[^\n]*|[()"]')
HEAD=re.compile(rb'\(\s*([^\s()"]+)(?:\s+"((?:[^"\\]++|\\.)*)")?')
VALUE=re.compile(rb'\(property\s+"Value"\s+"((?:[^"\\]++|\\.)*)"')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def modern(data,library=False):
    """Select direct children of the symbol bank. Never index drawing units."""
    start=0
    depth=0
    bank=0
    root=False
    for match in TOKEN.finditer(data):
        token=match[0][:1]
        if token==b';':continue
        if token==b'"':
            require(len(match[0])>1,'Truncated quoted value')
            continue
        if token==b'(':
            depth+=1
            if depth>3:continue
            head=HEAD.match(data,match.start())
            if not head:continue
            tag=head[1]
            if depth==1:
                require(not root and tag==(b'kicad_symbol_lib' if library else b'kicad_sch'),'Unexpected root')
                root=True
                if library:bank=1
            elif depth==2 and not library and tag==b'lib_symbols':bank=2
            elif bank and depth==bank+1 and tag==b'symbol':
                require(head[2],'Unnamed symbol')
                name=head[2].decode('utf8')
                start=match.start()
        else:
            if bank and depth==bank+1 and start:
                block=data[start:match.end()]
                value=VALUE.search(block)
                yield name,value[1].decode('utf8') if value else '',sha(block),start,match.end()
                start=0
            if depth==bank:bank=0
            depth-=1
            require(depth>=0,'Unbalanced closing parenthesis')
    require(root and depth==0 and not start,'Incomplete schematic')


def entries(data,kind):
    if kind=='legacy':
        return [(key,base,sha_,None,None) for key,base,sha_ in definitions(data)]
    return list(modern(data,kind in ('library','oomp')))


def catalogue_source(path):
    result=[]
    errors=[]
    try:
        m=read(path)
        for f in m['files']:
            name=f['path']
            ext=Path(name).suffix.lower()
            kind={'.lib':'legacy','.kicad_sym':'library','.kicad_sch':'embedded'}.get(ext)
            if not kind:continue
            src=checked(path.parent,name)
            try:
                require(src.resolve()==src,'Redirected source')
                raw=src.read_bytes()
                require(sha(raw)==f['sha256'],'Source hash mismatch')
                result.append((kind,path.parent.parent.name,m['upstream_repository'],m.get('upstream_commit',''),
                              str(src),f.get('source_url',''),f['sha256'],entries(raw,kind)))
            except Exception as exc:errors.append((str(src),str(exc)))
    except Exception as exc:errors.append((str(path),str(exc)))
    return result,errors


def local_index():
    OUT.mkdir(parents=True,exist_ok=True)
    paths=list((ROOT/CONFIG).glob('oomp_project_*/original/source_manifest.yaml'))
    errors=[]
    counts=Counter()
    con=sqlite3.connect(DB)
    con.executescript('''BEGIN;
    DROP TABLE IF EXISTS sources;
    DROP TABLE IF EXISTS symbols;
    CREATE TABLE sources(id INTEGER PRIMARY KEY,kind,owner,repository,revision,path,url,sha256);
    CREATE TABLE symbols(source INTEGER,identifier TEXT,name TEXT,value TEXT,digest TEXT,start INTEGER,stop INTEGER);
    ''')
    def add(kind,owner,repo,revision,path,url,digest,records):
        index=con.execute('INSERT INTO sources VALUES(NULL,?,?,?,?,?,?,?)',
                          (kind,owner,repo,revision,path,url,digest)).lastrowid
        con.executemany('INSERT INTO symbols VALUES(?,?,?,?,?,?,?)',
            ((index,key,key.split(':',1)[-1],value,hash_,start,end)for key,value,hash_,start,end in records))
        counts[kind+'_files']+=1
        counts[kind+'_entries']+=len(records)
    with ThreadPoolExecutor(max_workers=4) as pool:
        for i,(result,failed) in enumerate(pool.map(catalogue_source,paths),1):
            for item in result:add(*item)
            errors.extend(failed)
            if i%500==0:print(i,'manifests, errors',len(errors),flush=True)
    oomp=ROOT.parent/'oomp_electronic_version_5/kicad_libraries/OOMP.kicad_sym'
    raw=oomp.read_bytes()
    add('oomp','OOMP','oomp_electronic_version_5','',str(oomp),'',sha(raw),entries(raw,'oomp'))
    catalog=sqlite3.connect((BASE/'symbols.sqlite').as_uri()+'?mode=ro',uri=True)
    for label,repo,rev,n,lib,blob,digest,url in catalog.execute('SELECT * FROM sources'):
        records=[(lib+':'+name,parent,definition,None,None) for name,parent,definition in
                 catalog.execute('SELECT name,parent,definition FROM symbols WHERE blob=?',(blob,))]
        add('historical',label,repo,rev,str(BASE/'libraries'/label/n),url,digest,records)
    catalog.close()
    con.execute('CREATE INDEX by_id ON symbols(identifier)')
    con.execute('CREATE INDEX by_name ON symbols(name)')
    con.execute('CREATE INDEX by_value ON symbols(value)')
    con.commit()
    require(con.execute('PRAGMA integrity_check').fetchone()[0]=='ok','Index failed validation')
    con.close()
    put(OUT/'local.json',dict(counts=counts,manifests=len(paths),errors=errors))
    print(counts,'errors',len(errors),errors[:2])


if __name__=='__main__':
    local_index()

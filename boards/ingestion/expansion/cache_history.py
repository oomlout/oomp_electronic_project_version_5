"""Check exactly the missing project cache path on the ancestry of the pinned revision."""
from urllib.parse import urlencode,quote
from pathlib import PurePosixPath
from hashlib import sha256
import json,time
from .inventory import D,put
from .acquire import FULL,relative,request
from urllib.error import HTTPError

def history(x):
    file=PurePosixPath(x['pcb'])
    name=file.with_name(file.stem+'-cache.lib').as_posix()
    rev=x['rev']
    repo=x['repo']
    if name!=x['expected'] or not FULL.fullmatch(rev) or len(relative(repo).parts)!=2:
        raise ValueError('Invalid project pin')
    relative(name)
    url='https://api.github.com/repos/'+quote(repo)+'/commits?'+urlencode({'path':name,'sha':rev,'per_page':10})
    rows=json.loads(request(url,2_000_000))
    if not isinstance(rows,list):raise ValueError('Unexpected history')
    data=dict(repo=repo,revision=rev,path=name,lookup=url,commits=[],copies=[],limited=len(rows)==10)
    for row in rows:
        rev=row['sha']
        if not FULL.fullmatch(rev):raise ValueError('Invalid ancestor')
        data['commits'].append(rev)
        for check in [rev]+[p['sha'] for p in row['parents']]:
            if not FULL.fullmatch(check):raise ValueError('Invalid parent')
            base=f'https://raw.githubusercontent.com/{repo}/{check}/'
            try:
                cache=request(base+quote(name),8_388_608)
                if not cache.startswith(b'EESchema-LIBRARY Version '):continue
                sheet=request(base+quote(file.with_suffix('.sch').as_posix()),8_388_608)
            except HTTPError as e:
                if e.code==404:continue
                raise
            digest=sha256(cache).hexdigest()
            same=sha256(sheet).hexdigest()==x['schematic_sha256']
            data['copies'].append(dict(commit=check,sha256=digest,same_schematic=same))
            if same:
                put(D/'scope_review/historical'/digest,cache)
                return data
            break
    return data

def run():
    for p in sorted((D/'scope_review/libraries').glob('*.json')):
        x=json.loads(p.read_bytes())
        out=D/'scope_review/history'/p.name
        if out.exists():continue
        try:
            data=history(x)
            put(out,data)
            print(x['repo'],len(data['commits']),[c['same_schematic'] for c in data['copies']],flush=True)
        except Exception as e:
            print(x['repo'],str(e)[:110],flush=True)
            if isinstance(e,HTTPError) and e.code in (403,429):break
        time.sleep(.65)
if __name__=='__main__':run()


"""Immutable assignment inventory and atomic, per-project stage checkpoints."""
import csv, json, os, tempfile, time
from hashlib import sha256
from datetime import datetime, timezone
from ...common.working import ROOT, REPORT, digest, read
from ...analysis.working import check

D = REPORT/'harvest/catalogue'
HERE = ROOT/'boards/functional_blocks/catalogue'
_states=None


def cache_states():
    """Only the exclusive lead process can reuse these across its batch sequence."""
    global _states
    _states={}


def warm(rows,groups=()):
    # Fetch independent, immutable board files. Only the lead merges results.
    from concurrent.futures import ThreadPoolExecutor
    def board(row):
        s=current(row)
        if s.get('rendered') and s['status']!='blocked':
            for group in groups:
                indexed_file(row,group)
    with ThreadPoolExecutor(max_workers=4) as pool:
        for _ in pool.map(board,rows):
            pass


def indexed_file(r,group):
    file=D/group/(r['short']+'.json')
    expected=current(r)['artifacts'].get(file.relative_to(ROOT).as_posix())
    check(expected,'unverified '+str(file))
    return _indexed_file(file,expected)


from functools import lru_cache


@lru_cache(maxsize=4096)
def _indexed_file(file,sha):
    data=file.read_bytes()
    check(sha256(data).hexdigest()==sha,'shard changed '+str(file))
    return json.loads(data)


def utc():
    return datetime.now(timezone.utc).isoformat(timespec='milliseconds')


def encode(value):
    return json.dumps(value, ensure_ascii=False, separators=(',',':')).encode()


def hash_object(value):
    return sha256(encode(value)).hexdigest()


def put(path, value):
    data = value if isinstance(value,bytes) else value.encode() if isinstance(value,str) else encode(value)
    if not path.exists() or path.read_bytes()!=data:
        path.parent.mkdir(exist_ok=True,parents=True)
        with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        for delay in (.1,.5,None):
            try:
                os.replace(f.name,path)
                break
            except PermissionError:
                if delay is None:
                    raise
                time.sleep(delay)
    return sha256(data).hexdigest()


def load(path):
    return json.loads(path.read_bytes())


def inventory():
    snap = read(D/'snapshot.yaml')
    check(digest(D/'queue.csv')==snap['queue_sha256'],'queue hash')
    check(digest(REPORT/'survey.csv')==snap['survey_sha256'],'survey hash')
    with (D/'queue.csv').open(encoding='utf-8-sig',newline='') as f:
        rows = list(csv.DictReader(f))
    expected = {r['project_id']:r['short'] for r in rows+snap['baseline']}
    check(len(expected)==len(set(expected.values()))==snap['catalogue_count']==len(rows)+len(snap['baseline']),'duplicate')
    check(len(rows)==snap['remaining_count'] and len({r['batch'] for r in rows})==snap['batches'],'batch count')
    live = load(ROOT/'build/mcp/catalog.json')['boards']
    disk = {p.name for p in (ROOT/'parts').glob('oomp_project_*') if p.is_dir()}
    indexed = {b['id']:b['short'] for b in live}
    check(len(indexed)==len(live),'duplicate MCP inventory')
    absent = sorted(k for k,v in expected.items() if indexed.get(k)!=v or k not in disk)
    put(D/'inventory.json',dict(snapshot=digest(D/'snapshot.yaml'),queue=snap['queue_sha256'],
        verified=len(expected)-len(absent),missing_or_changed=absent,additions=sorted((disk|indexed.keys())-expected.keys())))
    return rows,snap['baseline'],set(absent)


def base(row):
    return ROOT/'parts'/row['project_id']/'oomp_normalized'


def packet(row):
    return D.parent/('wave_'+row['wave'].lower())/row['short']


def state(row):
    return D/'ledger'/(row['project_id']+'.json')


def current(row):
    k=row['project_id']
    if _states is not None and k in _states:
        return _states[k]
    value=load(state(row)) if state(row).exists() else {**row,'attempt':0,'stage':'queued','status':'pending','artifacts':{},'review':{}}
    if _states is not None:
        _states[k]=value
    return value


def event(data,stage,**updates):
    now=utc()
    data.update(stage=stage,updated=now,**updates)
    put(state(data),data)
    record={k:data.get(k) for k in ('updated','project_id','batch','worker','attempt','stage','status','reason','duration_s','key','next')}
    with (D/'events.jsonl').open('ab') as f:
        f.write(encode(record)+b'\n')
        f.flush()
        os.fsync(f.fileno())


def lease(data):
    # The runner holds the OS lock for the entire invocation. An orphaned lease
    # can only be reclaimed once the previous process has released that lock.
    if data.get('lease'):
        event(data,'recovered',prior_lease=data['lease'])
    event(data,'leased',worker='lead',attempt=data['attempt']+1,lease=os.getpid(),
          started=utc(),start_clock=time.time(),finished=None,status='working',reason='',next='verify inputs')


def finish(data,status,reason,action):
    event(data,'checkpoint',status=status,reason=reason,next=action,lease=None,
          finished=utc(),duration_s=round(time.time()-data['start_clock'],3))


def lock():
    import msvcrt
    f=(D/'run.lock').open('a+b')
    f.seek(0)
    msvcrt.locking(f.fileno(),msvcrt.LK_NBLCK,1)
    return f

def local_view(short):
    """The STCC4 project's canonical path is 260 characters at the Windows checkout root."""
    return 'blocks.html' if short=='758303' else 'functional_blocks.html'

"""Inspect a pinned public GitHub commit without checking out or fetching file blobs."""
from pathlib import Path
import os,re,subprocess,tempfile

def git(folder,args,*,probe=False):
    env=dict(os.environ,GIT_TERMINAL_PROMPT='0',GIT_NO_LAZY_FETCH='1',GIT_LFS_SKIP_SMUDGE='1')
    for key in ('GIT_DIR','GIT_WORK_TREE','GIT_INDEX_FILE','GIT_ALTERNATE_OBJECT_DIRECTORIES','GIT_OBJECT_DIRECTORY'):
        env.pop(key,None)
    if probe:env['GIT_TRACE_PACKET']='1'
    cmd=['git','-c','credential.helper=','-c','protocol.version=2','-c','protocol.allow=never',
         '-c','protocol.https.allow=always','-c','core.hooksPath=NUL','-c','gc.auto=0',*args]
    p=subprocess.run(cmd,cwd=folder,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0),
                     capture_output=True,timeout=90,env=env)
    if p.returncode:raise ValueError('Git tree metadata: '+p.stderr.decode('utf8','replace')[-250:])
    if b'filtering not recognized' in p.stderr:raise ValueError('Missing blob filtering')
    return p.stderr if probe else p.stdout

def entries(output):
    for entry in output.split(b'\0'):
        if not entry:continue
        header,raw=entry.split(b'\t',1)
        mode,kind,oid=header.decode('ascii').split()
        if kind!='blob' or mode not in ('100644','100755'):continue
        if not re.fullmatch('[a-f0-9]{40}',oid):raise ValueError('Invalid object')
        yield raw.decode('utf8'),oid

def obtain(repo,rev,destination,save,include,layout):
    if not re.fullmatch(r'[\w.-]+/[\w.-]+',repo) or not re.fullmatch('[a-f0-9]{40}',rev):
        raise ValueError('Unexpected repository or pin')
    url='https://github.com/'+repo+'.git'
    with tempfile.TemporaryDirectory(prefix='oomp-tree-')as tmp:
        folder=Path(tmp)
        git(folder,['init','--bare','--quiet','--template=','.'])
        capabilities=git(folder,['ls-remote','--refs',url,'refs/heads/main'],probe=True)
        if not any(b'fetch=' in line and b'filter' in line.split() and b'shallow' in line
                   for line in capabilities.splitlines()):raise ValueError('Server lacks filtered fetch')
        git(folder,['fetch','--no-write-fetch-head','--no-recurse-submodules','--no-tags','--depth=1',
                    '--filter=blob:none','--quiet',url,rev])
        objects=git(folder,['cat-file','--batch-all-objects','--batch-check=%(objecttype)']).splitlines()
        if set(objects)!={b'commit',b'tree'} or objects.count(b'commit')!=1:
            raise ValueError('Expected exactly one commit and its trees')
        if git(folder,['rev-parse','--verify',rev+'^{commit}']).decode().strip()!=rev:raise ValueError('Git pin changed')
        data=git(folder,['ls-tree','--full-tree','-rz',rev])
        files={n:[sha,None] for n,sha in entries(data) if include(n)}
        if not files:raise ValueError('No relevant CAD or notices at pinned revision')
        record=dict(repo=repo,commit=rev,files=files,layouts=[n for n in files if layout(n)],
                    evidence=dict(method='git-filtered-tree',tree_count=objects.count(b'tree'),blobs=0,
                                  root=git(folder,['rev-parse',rev+'^{tree}']).decode().strip()))
        save(destination,record)
        import json
        if json.loads(destination.read_bytes())!=record:raise ValueError('Tree receipt failed verification')
        return files


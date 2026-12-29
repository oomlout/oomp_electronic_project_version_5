"""Prepare a checked, reversible copy plan for the lead. No Git writes or rendering."""
import hashlib
import json
from pathlib import Path
import re
import subprocess

from boards.definitions.sources.working import checksum
from boards.functional_blocks.catalogue.ledger.working import put
from kicad_agents.work_queue import queue_lock


def assert_idle(live):
    from .sync import busy
    query=r"""$ErrorActionPreference='Stop'
    $processes=Get-CimInstance Win32_Process
    $report=Join-Path $PWD 'data_not_in_git\make_all\commit.log'
    $done=(Test-Path -LiteralPath $report) -and ((Get-Content -LiteralPath $report -Tail 1) -match '^ALL DONE! \d+ files processed\. \d+ batch commit\(s\) uploaded\.$')
    $building=$processes | Where-Object {
        # The double-click wrapper remains on PAUSE after its PowerShell child exits.
        # Never ignore the child, an active wrapper, or any other command line.
        $paused=$done -and $_.Name -eq 'cmd.exe' -and
            $_.CommandLine -match '(?i)\\cmd\.exe"?\s+/c\s+""[^"]+\\watch_make_all\.bat""\s*$' -and
            $_.CreationDate -lt (Get-Item -LiteralPath $report).LastWriteTime -and
            $_.ProcessId -notin $processes.ParentProcessId
        $_.ProcessId -ne $PID -and -not $paused -and $_.Name -match '^(pythonw?|pwsh|powershell|cmd)(\.exe)?$' -and
        $_.CommandLine -match 'boards\.build\.working\s+all|watch_make_all|make_all\.bat|action_commit_in_stages\.ps1'
    }
    if ($building) {'busy'} else {'idle'}"""
    state=subprocess.run(['powershell.exe','-NoProfile','-NonInteractive','-Command',query],cwd=live,
            text=True,capture_output=True,timeout=60,creationflags=subprocess.CREATE_NO_WINDOW)
    if state.returncode or state.stdout.strip()!='idle' or busy(live):
        raise ValueError('Shared checkout busy, keep working in staging')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def digest(path):
    if path.is_symlink() or path.resolve()!=path:raise ValueError('Unexpected redirect '+str(path))
    return checksum(path) if path.exists() else None


def relative(name,root):
    path=root/name
    if (not name or '\\' in name or ':' in name or path.resolve()!=path or
            not path.is_relative_to(root) or path.relative_to(root).as_posix()!=name or
            any(part in ('.git','..') for part in Path(name).parts)):
        raise ValueError('Unapproved destination '+name)
    return path


def code(staged,dest,approved):
    plan={}
    for name,record in approved.items():
        if not (name.startswith(('boards/','kicad_agents/','mcp_server/')) and name.endswith(('.md','.py'))
                or name in ('action_run_normalized_eagle.py','config/board_atlas/categories.yaml')):
            raise ValueError(name)
        src=relative(name,staged)
        if not src.is_file():raise ValueError('Missing staged source '+name)
        if name.endswith('.py'):compile(src.read_bytes(),name,'exec')
        target=relative(name,dest)
        expected=record['live']
        desired=checksum(src)
        now=digest(target)
        if now==desired:continue
        if now!=expected:raise ValueError('Review concurrent edits to '+name)
        plan[name]=(now,src.read_bytes())
    return plan


def append_memberships(raw,paths):
    import yaml
    text=raw.decode('utf8')
    membership=yaml.safe_load(text)
    prior={i:name for name,ids in membership.items() for i in ids}
    if len(prior)!=sum(map(len,membership.values())):raise ValueError('Duplicate pattern assignment')
    for short,pattern in sorted(paths.items()):
        if not re.fullmatch('[0-9a-f]{6}',short) or not pattern or pattern[0]!='board_pattern':
            raise ValueError('Invalid membership')
        category='/'.join(pattern[1:]) or 'review'
        if short in prior:
            if prior[short]!=category:raise ValueError('Conflicting pattern '+short)
            continue
        if category not in membership:raise ValueError('Review new taxonomy '+category)
        regex=r'(?m)^('+re.escape(category)+r':\s*\[[^\]]*)\]'
        text,count=re.subn(regex,lambda m:m[1]+(', ' if membership[category] else '')+json.dumps(short)+']',text)
        if count!=1:raise ValueError('Unexpected membership format '+category)
        membership[category].append(short)
    if yaml.safe_load(text)!=membership:raise ValueError('Edited unrelated memberships')
    return text.encode('utf8')


def registries(staged,dest,docs):
    from boards.functional_blocks.examples.working import encode
    mapping='config/functional_blocks/pattern_membership.yaml'
    numbers='config/functional_blocks/example_numbers.json'
    examples='config/functional_blocks/pattern_example_numbers.json'
    reserved='report/functional_blocks/harvest/catalogue/reservations.json'
    plan={}
    paths={d['short']:d['pattern_path'] for d in docs}
    if len(paths)!=len(docs):raise ValueError('Short ID collision')
    def plan_file(name,data):
        current=digest(relative(name,dest))
        if current!=sha(data):plan[name]=(current,data)
    plan_file(mapping,append_memberships((dest/mapping).read_bytes(),paths))
    current=json.loads((dest/reserved).read_bytes())
    candidate=json.loads((staged/reserved).read_bytes())
    by_part={}
    for k,r in candidate.items():
        by_part.setdefault(r['part'],[]).append(k)
    parts=set()
    for doc in docs:
        for b in doc['blocks']:
            name=b['part_id']
            placement=b['signatures']['placement']
            keys=[k for k in by_part[name] if candidate[k]['layouts'].get(placement)==b['layout']]
            if len(keys)!=1:raise ValueError('Reservation ambiguity '+name)
            key=keys[0]
            proposed=candidate[key]
            if key not in current and proposed['source'] not in paths:
                raise ValueError('Requires source board '+proposed['source'])
            out=current.setdefault(key,dict(proposed,layouts={}))
            if dict(out,layouts={})!=dict(proposed,layouts={}):raise ValueError('Existing design differs '+name)
            layout=out['layouts'].setdefault(placement,b['layout'])
            if layout!=b['layout'] or list(out['layouts'].values()).count(layout)!=1:
                raise ValueError('Conflicting layout '+name)
            parts.add(name)
    if current!=json.loads((dest/reserved).read_bytes()):plan_file(reserved,encode(current))
    for file,keys in ((numbers,parts),(examples,{'_'.join(path)+'/'+s for s,path in paths.items()})):
        source=json.loads((staged/file).read_bytes())
        before=json.loads((dest/file).read_bytes())
        result=dict(before)
        for k in sorted(keys):
            if result.setdefault(k,source[k])!=source[k]:raise ValueError('Conflicting address '+k)
        if len(set(result.values()))!=len(result):raise ValueError('Duplicate example path')
        if result!=before:plan_file(file,encode(result))
    return plan


def payload(dest,journal,name,item):
    # New board files already have a sealed staging copy. Keep journals small
    # and never hard-link editable live files to the evidence being reviewed.
    if item.get('staged'):
        if item['before'] is not None or not name.startswith(('config/part_details/','parts/')):
            raise ValueError('Unexpected staged path '+name)
        return relative(name,dest/'data_not_in_git/next_catalogue')
    return journal/'after'/name


def apply(plan,dest,journal,gate=assert_idle,*,staged=None):
    """A stopped transaction can be replayed from the saved worklist if destinations agree."""
    gate(dest)
    manifest={name:dict(before=prior,after=sha(content)) for name,(prior,content) in plan.items()}
    for name,expected in (staged or {}).items():
        item=manifest[name]
        if expected!=item['after']:raise ValueError('Invalid staging checksum '+name)
        item['staged']=True
        if digest(payload(dest,journal,name,item))!=expected:raise ValueError('Changed staging file '+name)
    file=journal/'changes.json'
    if file.exists():
        if manifest!=json.loads(file.read_bytes()):raise ValueError('Different transaction')
    else:
        for name,(prior,content) in plan.items():
            path=relative(name,dest)
            if digest(path)!=prior:raise ValueError('Edited before transfer '+name)
            if prior is not None:
                put(journal/'before'/name,path.read_bytes())
                if digest(journal/'before'/name)!=prior:raise ValueError('Changed during backup '+name)
            if not manifest[name].get('staged'):
                put(journal/'after'/name,content)
        put(file,manifest)
    replay(journal,dest,gate)


def replay(journal,dest,gate=assert_idle):
    manifest=json.loads((journal/'changes.json').read_bytes())
    for name,m in manifest.items():
        target=relative(name,dest)
        if digest(target) not in (m['before'],m['after']):raise ValueError('Unrecognized changes '+name)
        if digest(payload(dest,journal,name,m))!=m['after']:raise ValueError('Damaged transfer '+name)
        if m['before'] is not None and digest(journal/'before'/name)!=m['before']:raise ValueError('Damaged backup '+name)
    gate(dest)
    for name,m in manifest.items():
        target=relative(name,dest)
        current=digest(target)
        if current==m['after']:continue
        if current!=m['before']:raise ValueError('Concurrent modification '+name)
        data=payload(dest,journal,name,m).read_bytes()
        if sha(data)!=m['after']:raise ValueError('Changed transfer '+name)
        put(target,data)
        if digest(target)!=m['after']:raise ValueError('Transfer failed '+name)
    put(journal/'verified.json',dict(count=len(manifest),manifest=checksum(journal/'changes.json')))


def source_update(activate=False):
    from .inventory import ROOT,LIVE,D
    folder=D/'maintenance'
    with queue_lock(folder):
        approved=json.loads((folder/'sources.json').read_bytes())
        plan=code(ROOT,LIVE,approved)
        print(len(plan),'files awaiting transfer')
        if activate and plan:
            batch=sha(json.dumps({k:sha(v[1]) for k,v in plan.items()},sort_keys=True).encode())
            apply(plan,LIVE,folder/'transfers'/batch)
            for name in approved:
                approved[name]['live']=approved[name]['current']=digest(LIVE/name)
            put(folder/'sources.json',approved)


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--apply-code',action='store_true')
    source_update(parser.parse_args().apply_code)


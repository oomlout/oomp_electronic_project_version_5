"""Recheck recoverable format cases and assemble the independent review list."""
from collections import Counter
from pathlib import Path
import json
from kicad_agents.work_queue import queue_lock
from .sources import queue,load,BASE,WORK,put,require,sha,tree,blob_id,P
from .working import trial,Lookup,utc


def verify_record(r,folder):
    for name,h in r['files'].items():
        require(Path(name).name==name and sha((folder/name).read_bytes())==h,'Artifact drift '+name)
    if r['status']!='pin_match':return
    check=load(folder/'comparison.json')
    require(check['status']==r['status'] and check['pins']==check['numbered_pads']==r['pins'] and
            check['board_sha256']==check['sheet_sha256'] and not any(check[k]for k in
            ['unmatched_references','unmatched_pads','unmatched_pins','board_only','sheet_only']),'Pin comparison drift')
    ev=load(folder/'evidence.json')
    req=load(BASE/'requests'/(r['key']+'.json'))
    require({a['requested']for a in ev['symbols']}==set(req['used']) and ev['original_cache'] is False,
            'Incomplete definition coverage')
    require(ev['original']==load(WORK/'sources'/(r['key']+'.json')),'Source receipt changed')


def only_marks(c):
    extra=c.get('unconnected_board_only',[])
    return bool(extra and c['status']=='net_match_review' and c['board_sha256']==c['sheet_sha256']
        and not any(c[n]for n in ('unmatched_pins','unmatched_pads','unmatched_references','board_only','sheet_only'))
        and c['pins']+len(extra)==c['numbered_pads']
        and all(e['reference']=='Fiducial_Mark' and e['footprint'].split(':')[-1]=='Fiducial_Mark'
                and e['number']=='1' for e in extra))


def export(r,folder,area='review'):
    """Make original bytes available alongside a completely separate diagnostic recovery."""
    dest=WORK/area/r['key']
    inputs=load(WORK/'sources'/(r['key']+'.json'))
    t=tree(r['repo'],r['revision'])
    def copy(p,b):
        if p.exists():require(p.read_bytes()==b,'Edited review copy '+str(p))
        else:put(p,b)
        require(p.read_bytes()==b,'Incomplete review copy')
    for ext,item in inputs['files'].items():
        source=WORK/'objects'/item['blob']
        raw=source.read_bytes()
        require(str(P(r['path']).with_suffix(ext))==item['path'] and t[item['path']][0]==item['blob']==blob_id(raw)
                and sha(raw)==item['sha256'],'Pinned object mismatch')
        copy(dest/'original'/('working'+ext),raw)
    copy(dest/'original'/'sources.json',(WORK/'sources'/(r['key']+'.json')).read_bytes())
    for name in r['files']:
        copy(dest/'original_recovered'/name,(folder/name).read_bytes())
    copy(dest/'result.json',(folder/'result.json').read_bytes())


def recheck(x,r,lk):
    first=WORK/'boards'/x['key']
    repeat=r.get('reason','').startswith(('ValueError Paper layout','ValueError Prior recovery differs evidence',
             'ValueError Library nickname mismatch',
             'ValueError Missing or unsupported local alias parent +3.3V',
             'ValueError Missing or duplicate numbered footprint'))
    if r['status']=='net_match_review':
        proof=load(first/'comparison.json')
        repeat=bool(proof['unmatched_references'] and not proof['unmatched_pins'] and not proof['unmatched_pads'])
    if not repeat:return r,first
    path=WORK/'rechecked'/x['key']
    record=load(path/'result.json') if (path/'result.json').exists() else trial(x,lk,area='rechecked')
    verify_record(record,path)
    if r['status']=='net_match_review' and record['status']!='pin_match':return r,first
    if r['status']=='candidate' and record['status']=='deferred':return r,first
    return record,path


def main():
    lk=Lookup()
    final=[]
    for x in queue():
        key=x['key']
        folder=WORK/'boards'/key
        if not (folder/'result.json').exists():
            final.append(dict(key=key,repo=x['repo'],path=x['path'],revision=x['revision'],status='unresolved',
                reason=x['status'],priority=x['priority'],missing=x.get('missing',[])))
            continue
        r=load(folder/'result.json')
        verify_record(r,folder)
        r,folder=recheck(x,r,lk)
        require(all(x[k]==r[k] for k in ('revision','key','path','repo')),'Record mismatch')
        if r['status']=='pin_match':export(r,folder)
        if r['status']=='net_match_review' and only_marks(load(folder/'comparison.json')):
            export(r,folder,'fiducial_review')
            r=dict(r,fiducials_only=True)
        final.append(dict(r,folder=folder.relative_to(WORK).as_posix()))
    require(len(final)==len({r['key'] for r in final})==len(queue()),'Incomplete reconciliation')
    put(WORK/'results.json',final)
    summary=dict(utc=utc(),counts=Counter(r['status']for r in final),
        first52=Counter(r['status']for r in final if r['priority']==0),
        distinct_names=len({s['requested']for r in final if r['status']=='pin_match'
                    for s in load(WORK/r['folder']/'evidence.json')['symbols']}))
    put(WORK/'summary.json',summary)
    ok=[r for r in final if r['status']=='pin_match']
    marks=[r for r in final if r.get('fiducials_only')]
    put(WORK/'fiducial_review.json',marks)
    put(WORK/'pin_matches.json',ok)
    put(WORK/'pending.json',[r for r in final if r['status']!='pin_match'])
    lines=['# Legacy cache recovery','',f"{len(ok)} of {len(final)} input records passed the numbered pin and connectivity comparison.",
           '', 'The files in this review area are independent of the production queue. Original Git bytes are in each original folder. '
           'Recovered files use existing library or embedded definitions. The original cache was unavailable. '
           'Matching pin numbers and net membership cannot establish the original library edition, artwork, electrical pin types, or physical operation.',
           '', '[Pin matches](pin_matches.json) · [Review cases](pending.json) · [All evidence](results.json) · [Attempt log](events.jsonl)',
           '', '| Result | First 52 | All |','|---|---:|---:|']
    desc={'pin_match':'References, numbered pins and multi-pin nets agree',
          'net_match_review':'Multi-pin nets agree, pad or reference differences remain',
          'connectivity_conflict':'Connectivity differs','candidate':'Cache assembled, comparison blocked',
          'deferred':'Cache assembly blocked','unresolved':'Insufficient source evidence'}
    for k,label in desc.items():
        lines.append(f"| {label} | {summary['first52'][k]} | {summary['counts'][k]} |")
    standalone=WORK/'standalone.json'
    if standalone.is_file():
        standalone_data=load(standalone)
        checked={r['key']:r['schematic'] for r in standalone_data['records']}
        if checked=={r['key']:r['files']['working.kicad_sch'] for r in ok}:
            lines+=['',f"KiCad {standalone_data['kicad']} reopened all {len(ok)} matched schematics without adjacent library files. "
                    '[Standalone checks](standalone.json)']
    lines+=['','## Unconnected fiducials','',
            f"{len(marks)} of the review cases differ only by unconnected numbered pads explicitly named Fiducial_Mark. These remain outside the pin matches.",
            '', '[Fiducial evidence](fiducial_review.json) · [Inspection copies](fiducial_review/)',
            '','## Inspection copies','',
            'Use the embedded schematic for inspection. The legacy cache link appears only when all symbols came from older library records. '
            'The evidence file records revision, source location, hashes, competing editions and selected definitions.',
            '', 'The alternatives column counts symbol names with more than one distinct source definition. '
            'Zero means the search found one definition per name.',
            '', '| Project | Upstream layout | Numbered pins | Nets | Alternatives | Files |','|---|---|---:|---:|---:|---|']
    for r in sorted(ok,key=lambda r:(r['repo'].lower(),r['path'])):
        root='review/'+r['key']
        rec=root+'/original_recovered'
        links=f'[Schematic]({rec}/working.kicad_sch) · [PCB]({root}/original/working.kicad_pcb) · [Symbols]({rec}/working-cache.kicad_sym) · [Evidence]({rec}/evidence.json)'
        if 'working-cache.lib' in r['files']:links+=f' · [Legacy cache]({rec}/working-cache.lib)'
        lines.append(f"| {r['repo']} | {r['path'].replace('|','&#124;')} | {r['pins']} | {r['nets']} | {r['multiple']} | {links} |")
    put(WORK/'README.md','\n'.join(lines)+'\n')
    print(summary)


if __name__=='__main__':
    with queue_lock(WORK):main()

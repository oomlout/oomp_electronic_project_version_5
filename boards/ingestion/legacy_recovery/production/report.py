"""Refresh the evidence-backed local progress report, including incomplete jobs."""
from collections import Counter,defaultdict
from datetime import datetime,timezone
from functools import lru_cache
from pathlib import Path
from statistics import median
import argparse,json,os,time,shutil
from boards.ingestion.collect.catalogue import ROOT,SITE,load,checksum,require
from boards.ingestion.collect.transfer import utc
from .intake import RUN,put
from kicad_agents.work_queue import queue_lock


def rel(p):
    return Path(os.path.relpath(p,RUN)).as_posix()


def cell(s):
    return ' '.join(str(s).replace('|','&#124;').split())


def rate(x,y):
    return f'{100*x/y:.1f}%' if y else '—'


@lru_cache(maxsize=240)
def matches(board,digest):
    file=ROOT/'parts'/board/'oomp_normalized/oomp/matches.json'
    require(checksum(file)==digest,'Changed match receipt '+board)
    return load(file)['references']


def summarize():
    rows=load(RUN/'intake.json')
    def optional(file):
        return load(RUN/file) if (RUN/file).exists() else {}
    classification=optional('classification.json')
    reviews={x['key']:x for x in classification.get('boards',[])}
    verification=optional('verification.json')
    statistics=optional('coverage.json')
    explanations={
        '90f74994dabb':'KiCad drops ground from non-plated holes H1 through H4.',
        '0792a0a6cdcc':'KiCad drops ground from non-plated pad 0 on j1 through j4.',
        '5098df8105f3':'KiCad drops ground from non-plated pad 0 on j1 through j4.',
        'e9afd7e86c8d':'Four lines on Margin. No source outline on Edge.Cuts.',
        'f3d8eab67c1f':'Only silkscreen graphics. No source outline on Edge.Cuts.'}
    now=utc()
    totals=Counter()
    refs=Counter()
    accepted=Counter()
    unresolved=Counter()
    reasons=Counter()
    stages=defaultdict(list)
    profiles=[]
    failures=[]
    missing=[]
    pending=[]
    catalogues=set()
    for key,row in rows.items():
        name=row.get('id','')
        info=dict(key=key,id=name,repo=row['repo'],path=row['path'],intake=row['status'],recovery=row['recovery'])
        profiles.append(info)
        totals[row['status']]+=1
        if row['status']!='ingested':
            info.update(reason=row.get('reason'),existing=row.get('existing'))
            continue
        b=ROOT/'parts'/name
        n=b/'oomp_normalized'
        info['file']=rel(b/'README.md' if (b/'README.md').is_file() else ROOT/'config/part_details'/name/'working.yaml')
        for stage in ('match','build'):
            p=RUN/stage/(key+'.json')
            if not p.exists():break
            r=load(p)
            require(r['id']==name,'Receipt identity changed')
            stages[stage].append(r)
            info[stage]=r['status']
            info[stage+'_seconds']=r['seconds']
            if r['status']!='ok':
                totals[stage+'_errors']+=1
                message=explanations.get(key) if stage=='match' else None
                info['reason']=message or r['error'] or 'See log'
                failures.append((key,stage,row['repo']+' · '+row['path']+' · '+info['reason']))
                break
            totals[stage]+=1
            if stage=='match':
                catalogues.add(r['catalogue'])
                d=Counter()
                for ref,v in matches(name,r['matches']).items():
                    if v['status']=='not_applicable':d['excluded']+=1
                    elif v['accepted'] and v['oomp_id']:
                        accepted[v['oomp_id']]+=1
                        d['accepted']+=1
                    else:
                        label='candidate' if v.get('proposed_oomp_id') or v.get('candidates') else 'unknown'
                        d[label]+=1
                        infer=v.get('inferred') or {}
                        desc=tuple(str(infer.get(k) or '')for k in ('kind','value','package_size','mpn'))
                        unresolved[desc]+=1
                        reason=' '.join(v.get('reasons') or [])
                        reasons[reason]+=1
                        missing.append(dict(id=name,reference=ref,group=label,evidence=v))
                eligible=d['accepted']+d['candidate']+d['unknown']
                info.update(coverage=rate(d['accepted'],eligible),references=d,eligible=eligible)
                refs.update(d)
                if eligible:totals['all_matched' if eligible==d['accepted'] else 'zero_accepted' if not d['accepted'] else 'mixed']+=1
                if r['pending']:
                    pending.append(name)
            else:
                for field in ('reference','pcb','schematic','modules'):
                    if r.get(field):totals[field]+=1
                info.update(modules=r.get('modules'),model_coverage=r['models'],issues=r['issues'])
                if key in reviews and r.get('modules'):
                    check=reviews[key]
                    info['modules']=dict(r['modules'],issues=check['issues'])
                    info['proposal']=check['proposal']
                    info['pattern_draft']=check.get('pattern')
                if info.get('modules') and not info['modules']['issues']:totals['partition_clean']+=1
                if r['issues']:failures.append((key,stage,' / '.join(r['issues'])))
                if r.get('reference') and r.get('pcb') and r.get('schematic'):totals['checked']+=1
                if r['pending']:totals['linked_pending']+=1
    timings={}
    for stage,items in stages.items():
        items=[json.loads(line) for line in (RUN/stage/'events.jsonl').read_text('utf8').splitlines() if line and not json.loads(line).get('refreshed')]
        duration=sum(x['seconds']for x in items)
        timings[stage]=dict(attempts=len(items),seconds=round(duration,1),median=round(median(x['seconds']for x in items),1),
                           rate_per_active_hour=round(3600*len(items)/max(1,duration),2))
    free=round(shutil.disk_usage(ROOT).free/2**30,2)
    out=dict(utc=now,totals=totals,decisions=refs,accepted_ids=len(accepted),unresolved_signatures=len(unresolved),
             active_times=timings,free_gib=free,catalogue_hashes=sorted(catalogues),boards=profiles)
    put(RUN/'report.json',out)
    put(RUN/'unmatched.json',missing)
    put(RUN/'matched_ids.json',dict(accepted.most_common()))
    put(RUN/'render_pending.txt',''.join(n+'\n'for n in pending))
    eligible=sum(refs.values())-refs['excluded']
    lines=['# Recovered KiCad projects','',now[:19].replace('T',' ')+' UTC · Local build · 3D deferred','',
        f"**Matching ran on {totals['match']} of {totals['ingested']} installed boards** · **{refs['accepted']:,} of {eligible:,} eligible references accepted ({rate(refs['accepted'],eligible)})**",
        '',f"From {len(rows)} recovered designs, {totals['duplicate']} duplicate and {totals['deferred']} identity holds remain outside this build. "
        f"Disk space remaining is {free} GiB.",'',
        '[Detailed results](report.json) · [Unresolved references](unmatched.json) · [OOMP IDs](matched_ids.json) · [Future renders](render_pending.txt) · [Original recovery](../README.md)',
        '', '## Production evidence','', '| Stage | Boards |','|---|---:|']
    for k,title in [('ingested','Sources installed'),('match','Conversion and matching finished'),('match_errors','Conversion or matching failed'),
        ('build','Linked CAD validated and build returned'),('build_errors','Build failed'),('reference','Reference files and PDF checks passed'),
        ('pcb','MCP layer checks passed'),('schematic','MCP schematic checks passed'),('checked','All three output checks passed'),
        ('modules','Block proposals generated'),('partition_clean','Proposals without partition issues'),('linked_pending','Linked CAD with render request')]:
        lines.append(f'| {title} | {totals[k]} |')
    if classification:
        lines+=['',f"[Circuit review](circuits.md) · {sum(classification['patterns'].values())} draft profiles across {len(classification['patterns'])} suggested patterns. No automatic approvals."]
    if verification:
        t=verification['totals']
        review=[]
        for record in verification['checked']:
            if any(record['models'].get(k) for k in ('missing_model','placement_review')):
                model_file=ROOT/'parts'/record['id']/'oomp_normalized/oomp/model_references.json'
                review.extend(dict(id=record['id'],placement=row,source=rel(model_file))
                              for row in load(model_file)['placements'] if row['status'] in ('missing_model','placement_review'))
        put(RUN/'model_review.json',review)
        lines+=['','## File verification','',
            f"[Independent checks](verification.json) covered {len(verification['checked'])} projects with {len(verification['errors'])} exceptions. "
            f"Both the PCB and schematic were checked against {t['accepted']:,} accepted references. "
            f"The output includes {t['images']:,} presentation images and previews, {t['pdfs']:,} presentation PDFs and {t['mcp_views']:,} PCB views.",
            '',f"Model placement succeeded for {t['models'].get('placed',0):,} items. {t['models'].get('placement_review',0)} need placement review and {t['models'].get('missing_model',0)} have missing model files. [Model review](model_review.json)",
            '', 'KiCad files retain their original geometry and carry OOMP_ID properties. The library installation lacks its own pcbnew Python executable for master footprint comparison. '
            f"Recorded footprint substitutions total {t['substitutions'].get('footprints_converted',0)}. See the per-project conversion reports for the exact reasons."]
    lines+=['','A queued render records a request. Model coverage varies by board. Proposed blocks still require classification review. No 3D images or hardware tests were performed.',
        '','## Component matching','',f"{refs['accepted']:,} accepted references use {len(accepted):,} distinct OOMP IDs. "
        f"{refs['candidate']:,} unresolved references have suggestions and {refs['unknown']:,} have none. "
        f"{refs['excluded']:,} non-applicable references are outside the denominator. "
        f"{totals['all_matched']} boards have every eligible reference accepted, {totals['mixed']} have partial coverage and {totals['zero_accepted']} have no accepted references.",
        '', '### Frequent unresolved values','', 'Groups combine the inferred kind, value, package and part number. They may include board features or multiple physical designs.','',
        '| Group | References |','|---|---:|']
    if statistics and statistics['boards']==totals['match']:
        excluded=statistics['totals']['features']
        lines[-2:-2]=[f"[Geometry audit](matching.md) · {excluded} additional board features among unresolved results. The estimated rate excluding these is {rate(refs['accepted'],eligible-excluded)}. [Recurring gaps](gaps.json)",'']
    for desc,count in unresolved.most_common(20):lines.append(f"| {cell(' · '.join(x for x in desc if x) or 'No inferred value')} | {count} |")
    lines+=['','## Timing','', 'The two stages overlap. Active time includes unsuccessful attempts.','',
            '| Stage | Attempts | Worker minutes | Median seconds | Boards per active hour |','|---|---:|---:|---:|---:|']
    for k,d in timings.items():lines.append(f"| {k} | {d['attempts']} | {d['seconds']/60:.1f} | {d['median']} | {d['rate_per_active_hour']} |")
    lines+=['','## Exceptions','']
    for p in profiles:
        if p['intake']!='ingested':lines.append(f"- {p['repo']} · {cell(p['path'])} · {cell(p['reason'])}")
    for key,stage,msg in failures:lines.append(f'- [{key}]({stage}/{key}.log) · {cell(msg)[:250]}')
    lines+=['','## Board register','', 'Select the project to open its README or definition. Stage links open the corresponding logs.',
            '','| Project | Match | Accepted | Coverage | Build | Block proposal |','|---|---|---:|---:|---|---|']
    for p in profiles:
        if p['intake']!='ingested':continue
        k=p['key']
        def link(stage):
            if stage not in p:return '—'
            return f"[{p[stage]} · {p[stage+'_seconds']:.0f}s]({stage}/{k}.log)"
        label=cell(p['repo']+' · '+Path(p['path']).stem)
        value=str(p['references']['accepted'])+' / '+str(p['eligible']) if 'references' in p else '—'
        mod=p.get('modules')
        proposal=p.get('proposal',f'proposals/{k}.json')
        counts=f"[{mod['blocks']} blocks · {len(mod['issues'])} issues]({proposal})" if mod else '—'
        lines.append(f"| [{label}]({p['file']}) | {link('match')} | {value} | {p.get('coverage','—')} | {link('build')} | {counts} |")
    put(RUN/'README.md','\n'.join(lines)+'\n')
    print(now,dict(totals),dict(refs),flush=True)
    return totals


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--watch',action='store_true')
    args=parser.parse_args()
    with queue_lock(RUN/'reports'):
        while True:
            t=summarize()
            if (not args.watch or (RUN/'stop').exists() or
                    (t['match']+t['match_errors']==t['ingested'] and t['build']+t['build_errors']==t['match'])):break
            time.sleep(60)

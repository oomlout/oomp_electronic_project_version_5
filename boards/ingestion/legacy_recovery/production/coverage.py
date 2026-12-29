"""Independent matching audit. Never change the recorded match classification."""
from collections import Counter,defaultdict
import re
from kicad_agents import kicad_sexpr as sx
from boards.ingestion.collect.catalogue import ROOT,require,load,checksum
from boards.ingestion.collect.transfer import utc
from .intake import RUN,put
from .report import rel,cell,rate


def physical_feature(ref,fp):
    pads=sx.children(fp,'pad')
    shape=fp[1].split(':')[-1]
    if not pads and re.fullmatch(r'(?:CE|RoHS|WEEE|Logo)(?:[_-].+)?',shape,re.I):
        return 'Padless artwork'
    if len(pads)!=1:return ''
    pad=pads[0]
    if (not pad[1] and pad[2:4]==['np_thru_hole','circle'] and not sx.children(pad,'net')
            and sx.child(pad,'drill') and sx.child(pad,'size')[1:]==[sx.child(pad,'drill')[1]]*2
            and re.search(r'drill|mountinghole',shape,re.I)):
        return 'Unplated mounting hole'
    if (re.fullmatch(r'TP\d+',ref) and re.fullmatch(r'Testpoint_smd_1mm',shape,re.I)
            and pad[2:4]==['smd','circle'] and sx.child(pad,'size')[1:]==['1','1']
            and sx.child(pad,'layers')[1:] in (['F.Cu','F.Mask'],['B.Cu','B.Mask'])):
        return 'Bare test pad'
    return ''


def audit(r):
    project=r['id']
    n=ROOT/'parts'/project/'oomp_normalized'
    pcb=n/'original_converted/working.kicad_pcb'
    match=n/'oomp/matches.json'
    require(checksum(match)==r['matches'],'Stale matching receipt '+project)
    data=load(match)
    require(checksum(pcb)==data['pcb_sha256'],'Unexpected board '+project)
    root=sx.parse(pcb.read_text('utf-8-sig'))
    by_ref=defaultdict(list)
    for f in sx.children(root,'footprint'):
        by_ref[sx.property_value(f,'Reference')].append(f)
    counts=Counter()
    rows=[]
    accepted=Counter()
    for name,m in data['references'].items():
        if m['status']=='not_applicable':
            counts['excluded']+=1
            continue
        counts['eligible']+=1
        if m['accepted']:
            require(m['oomp_id'],'Accepted without ID')
            counts['accepted']+=1
            accepted[m['oomp_id']]+=1
            continue
        group=by_ref[name]
        if len(group)>1 and m['inferred'].get('value'):
            # Repeated VAL references on CE and WEEE logos are only attributable
            # when a single footprint has the same recorded value.
            group=[f for f in group if sx.property_value(f,'Value')==m['inferred']['value']]
        fp=group[0] if len(group)==1 else None
        feature=physical_feature(name,fp) if fp else ''
        if feature:counts['features']+=1
        elif m.get('candidates') or m.get('proposed_oomp_id'):counts['suggestions']+=1
        else:counts['unknown']+=1
        rows.append(dict(reference=name,value=m['inferred'].get('value'),feature=feature,
            footprint=fp[1] if fp else None,pads=len(sx.children(fp,'pad')) if fp else None,
            kind=m['inferred']['kind'],proposed_id=m['proposed_oomp_id'],reasons=m['reasons']))
    require(counts['accepted']==r['counts']['matched_component_count'] and
            len(rows)==r['counts']['unmatched_physical_component_count'],'Inconsistent counts '+project)
    return dict(version=2,key=r['key'],id=project,counts=counts,accepted=accepted,rows=rows,
                matches=r['matches'],pcb=data['pcb_sha256'])


def main():
    records=[]
    totals=Counter()
    features=Counter()
    groups=defaultdict(list)
    accepted=Counter()
    for p in sorted((RUN/'match').glob('????????????.json')):
        r=load(p)
        if r['status']!='ok':continue
        path=RUN/'coverage'/p.name
        if path.exists() and load(path).get('version')==2:
            a=load(path)
            require(a['matches']==r['matches'],'Changed matching record')
        else:
            a=audit(r)
            put(path,a)
        records.append(a)
        totals.update(a['counts'])
        accepted.update(a['accepted'])
        for row in a['rows']:
            if row['feature']:features[row['feature']]+=1
            else:groups[row['value'],row['footprint']].append([a['key'],row['reference']])
    ranked=sorted(groups.items(),key=lambda item:(-len(set(k for k,r in item[1])),-len(item[1]),str(item[0])))
    put(RUN/'gaps.json',[dict(value=v,footprint=f,boards=len({k for k,r in items}),references=items)
          for (v,f),items in ranked])
    put(RUN/'coverage.json',dict(utc=utc(),boards=len(records),totals=totals,features=features,
                           accepted_ids=len(accepted),groups=len(ranked)))
    denominator=totals['eligible']-totals['features']
    lines=['# Matching review','',utc()[:19].replace('T',' ')+' UTC','',
        f"{len(records)} matched boards · {len(accepted)} distinct accepted OOMP IDs",'',
        '| Measure | Accepted | Denominator | Rate |','|---|---:|---:|---:|',
        f"| Saved matching results | {totals['accepted']} | {totals['eligible']} | {rate(totals['accepted'],totals['eligible'])} |",
        f"| Estimate excluding verified physical features | {totals['accepted']} | {denominator} | {rate(totals['accepted'],denominator)} |",
        '', 'The estimate leaves the stored results unchanged. It omits only the geometry and footprint cases below. Other non-purchasable features may remain.',
        '',*[f'- {kind} · {count}'for kind,count in features.most_common()],'',
        f"After excluding these features, {totals['suggestions']} unresolved references have suggestions and {totals['unknown']} have none. "
        f"{totals['excluded']} references were already marked inapplicable.",'',
        '## Recurring gaps','', 'Grouped by printed value and footprint. Inspect the evidence before treating a group as a new library part.',
        '', '[All groups](gaps.json) · [Unresolved decisions](unmatched.json)','',
        '| Value | Footprint | Boards | References |','|---|---|---:|---:|']
    for (v,f),items in ranked[:30]:
        lines.append(f'| {cell(v)} | {cell(f)} | {len(set(k for k,r in items))} | {len(items)} |')
    lines+=['','## Boards','','| Board evidence | Accepted | Eligible | Features | Saved coverage |','|---|---:|---:|---:|---:|']
    for a in sorted(records,key=lambda r:r['counts'].get('accepted',0)/max(r['counts'].get('eligible',0),1),reverse=True):
        c=Counter(a['counts'])
        lines.append(f"| [{a['id'].removeprefix('oomp_project_github_')}](coverage/{a['key']}.json) | {c['accepted']} | {c['eligible']} | {c['features']} | {rate(c['accepted'],c['eligible'])} |")
    put(RUN/'matching.md','\n'.join(lines)+'\n')
    print(len(records),totals,features,flush=True)


if __name__=='__main__':main()

"""Compare like roles across manufacturers. A shared purpose never merges public designs."""
import csv
from collections import defaultdict
from ...ledger.working import D,ROOT,load,read,check,digest,put,local_view


def manufacturer(owner):
    return 'sparkfun' if owner=='sparkfun_x' else owner


def compare():
    from ..working import tabulate
    folder=D/'reconciliation'
    summary=load(folder/'summary.json')
    check(summary['records']==digest(folder/'boards.csv') and summary['comparison_file']==digest(folder/'design_comparisons.csv'),
          'reconcile inventory before comparison')
    with (folder/'boards.csv').open(encoding='utf8') as stream:
        accepted={x['short']:x for x in csv.DictReader(stream) if x['status']=='complete'}
    with (folder/'design_comparisons.csv').open(encoding='utf8') as stream:
        strict=[v['vendors'].split() for v in csv.DictReader(stream)]
    with (D/'queue.csv').open(encoding='utf-8-sig') as stream:
        owners={r['short']:r['owner'] for r in csv.DictReader(stream)}
    examples=defaultdict(lambda:defaultdict(list))
    seen=set()
    pilot={}
    for file in [D.parent.parent/'block_search.json',D/'search.json']:
        for h in load(file):
            k=h['board']
            if k not in accepted:
                continue
            r=accepted[k]
            check(r['project_id']==h['project'] and (k,h['block']) not in seen,'example membership')
            seen.add((k,h['block']))
            if r['wave']=='pilot' and k not in pilot:
                path=ROOT/h['analysis']
                check(digest(path)==r['analysis_sha256'],'pilot hash')
                doc=read(path)
                owners[k]=doc['owner']
                pilot[k]={b['id']:b['signatures'] for b in doc['blocks']}
            sig=pilot[k][h['block']] if k in pilot else h['signatures']
            vendor=manufacturer(owners[k])
            examples[h['path']][vendor].append(dict(h,signatures=sig))
    check(len(seen)==summary['by_status']['complete']['blocks'],'role scope')
    rows=[]
    for role,groups in sorted(examples.items()):
        if len(groups)<2:
            continue
        chosen=[]
        for vendor,items in sorted(groups.items()):
            best=min(items,key=lambda h:(h['board'] not in pilot,len(h['references']),h['board'],h['block']))
            chosen.append(best)
            sig=best['signatures']
            fragment=(best['board']+'/' if best['board'] in pilot else '')+best['block']
            path='parts/'+best['project']+'/oomp_normalized/presentation/'+local_view(best['board'])
            check((ROOT/path).exists(),'missing comparison example')
            rows.append(dict(role=role,vendor=vendor,boards=len({x['board'] for x in items}),occurrences=len(items),
               designs=len({x['part'] for x in items}),example=best['board']+'/'+best['block'],part=best['part'],
               references=' '.join(best['references']),nets=' '.join(best['nets']),circuit=sig['circuit'],
               placement=sig.get('placement',''),schematic=sig.get('schematic',''),routing=sig.get('routing',''),
               diagram=path+'#'+fragment,analysis=best['analysis']))
    filename='vendor_comparisons.csv'
    tabulate(filename,rows,'role vendor boards occurrences designs example part references nets circuit placement schematic routing diagram analysis'.split())
    summary.update(cross_source_labels=sum(len(set(v))>1 for v in strict),
                   cross_vendor=sum(len(set(map(manufacturer,v)))>1 for v in strict),
                   vendor_roles=len({r['role']for r in rows}),vendor_groups=len(rows),
                   vendor_comparisons=digest(folder/filename))
    put(folder/'summary.json',summary)
    print(summary['cross_source_labels'],summary['cross_vendor'],summary['vendor_roles'],len(rows))


if __name__=='__main__':
    compare()

"""Cross-check functions, pin evidence, deep links and exact MCP filtering."""
import sys
from collections import Counter, defaultdict
from ...ledger.working import D, ROOT, check, inventory, base, digest, load, put, utc
from ...ledger.working import local_view
from ..index.working import MANIFEST, NAV, compact, fragment, rel
from mcp_server.functions.search_functional_blocks.working import working as search


def verify(waves):
    rows,old,missing=inventory()
    from ..working import OVERRIDES
    records=load(MANIFEST)
    groups=defaultdict(set)
    counts=Counter()
    seen=set()
    pages={}
    index=(NAV/'BY_FUNCTION.md').read_text(encoding='utf8')
    for row in old+rows:
        k=row['short']
        if waves and row.get('wave','pilot') not in waves and k not in waves:
            continue
        if not waves and k not in records:
            check(not (base(row)/'analysis/functional_blocks.yaml').exists(),'absent header record '+k)
            continue
        item=records[k]
        check(row['project_id']==item['project_id'] and item['project_id'] not in missing,'ID mismatch '+k)
        counts['examined']+=1
        omitted=set(OVERRIDES.get(k,{}))-{h['ref'] for h in item['items']}
        check(not omitted,k+' omitted reviewed headers '+str(sorted(omitted)))
        for h in item['items']:
            check(h['types'] and h['purpose'] and h['description'],k+' incomplete header description')
        if not item['items']:
            continue
        folder=base(row)
        pres=folder/'presentation'
        view=pres/'header_functions.md'
        data=load(folder/'analysis/header_functions.yaml')
        check(item['source']==data['source_sha256']==digest(folder/'analysis/functional_blocks.yaml'),k+' analysis')
        check(len(item['files'])==2 and all(digest(ROOT/p)==sha for p,sha in item['files'].items()),k+' generated files')
        check(compact(data['headers'])==item['items'],k+' inconsistent header data')
        check((pres/'functional_blocks.html').exists(),k+' diagram')
        md=view.read_text(encoding='utf8')
        for h in data['headers']:
            counts['headers']+=1
            seen.add(k)
            counts['pins']+=len(h['assignments'])
            link=fragment(k,h['block'],'wave' not in row)
            check('('+local_view(k)+'#'+link+')' in md,k+' missing header fragment')
            for t in h['types']:
                groups[t].add((k,h['block'],h['ref']))
                file=NAV/'by_function'/(t+'.md')
                if t not in pages:
                    check('(by_function/'+t+'.md)' in index,t)
                    pages[t]=file.read_text(encoding='utf8')
                for url in [rel(file,view),rel(file,pres/local_view(k))+'#'+link]:
                    check('('+url+')' in pages[t],k+' header link '+url)
    for t,hits in groups.items():
        # One actual type query per group, verified against the board shard.
        k,b,ref=sorted(hits)[0]
        result=search(board=k,header_type=t,limit=50)
        values=result['items']
        for offset in range(50,result['total'],50):
            values.extend(search(board=k,header_type=t,limit=50,offset=offset)['items'])
        check({x['block'] for x in values}=={i for j,i,r in hits if j==k},k+' search '+t)
        check(all(any(t in h['types'] for h in x['headers']) and (ROOT/x['header_evidence']).exists()
            for x in values),k+' header references')
    result=dict(waves=waves,boards_with_headers=len(seen),types=len(groups),counts=dict(counts),
                by_type={t:len(v) for t,v in groups.items()},checked=utc())
    put(D/'headers'/('verified_'+('_'.join(waves) or 'all')+'.json'),result)
    print(counts,'on',len(seen),'boards with',len(groups),'functions')


if __name__=='__main__':
    verify(sys.argv[1:])

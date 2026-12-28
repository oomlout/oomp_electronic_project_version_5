"""Rebuild the original pilot and approved Wave A boards. Survey is a separate read-only pass."""
import argparse
from collections import Counter
from pathlib import Path
import json
import pymupdf as pdf
from .analysis.working import analyze, check, key
from .common.working import ROOT, CONFIG, LIB, REPORT, catalog, digest, read, save
from .drawing.working import render, PAIRS
from .evidence.working import annotate
from .library.working import build

PILOTS = ['dac161','d44969','ab2406','cd881f','6afc22']


WAVE_A = ['d42e21','a1aca7','0c4fe4','fc6419','655b72']


def load():
    index=catalog()
    specs=read(CONFIG/'pilots.yaml')
    check(set(specs)==set(PILOTS),'pilot list')
    wave=read(CONFIG/'wave_a.yaml')
    check(set(wave)==set(WAVE_A),'Wave A allow-list')
    specs.update(wave)
    results=[]
    for short in PILOTS+WAVE_A:
        board,=[row for row in index if row['short']==short]
        results.append(analyze(board,specs[short]))
    annotate(results,WAVE_A)
    patterns={ex['board']:ex.get('source_pattern','_'.join(row['path'])) for row in read(CONFIG/'board_patterns.yaml')
              for ex in row.get('examples',[])}
    for d,*_ in results:
        if d['short'] in WAVE_A:
            d['board_pattern']=patterns[d['short']]
    return results


def pictures(results):
    for data,base,*_ in results:
        for ext in ('png','pdf','svg'):
            yield base/f'presentation/functional_blocks.{ext}'
        yield base/'presentation/functional_block_details.pdf'
    for stem in PILOTS+WAVE_A+['boards','wave_a','pairs','comparisons']:
        for ext in ('png','pdf'):
            yield REPORT/f'{stem}.{ext}'


def verify(results, records):
    for name,item in records.items():
        saved=read(LIB/name/'working.yaml')
        check(saved==item,name)
        if item['parent_id']:
            check(name in records[item['parent_id']]['children'],name)
    for d,base,*_ in results:
        check(read(base/'analysis/functional_blocks.yaml')==d,d['short'])
        for b in d['blocks']:
            check(any(o['project_id']==d['project_id'] and o['block']==b['id'] for o in records[b['part_id']]['occurrences']),b['part_id'])
        with pdf.open(base/'presentation/functional_block_details.pdf') as doc:
            check(len(doc)==len(d['blocks']),d['short'])
            for p,b in zip(doc,d['blocks']):
                check(b['label'] in p.get_text() and len(p.get_xobjects())>0,(d['short'],b['label']))
        with pdf.open(base/'presentation/functional_blocks.pdf') as doc:
            text=' '.join(doc[0].get_text().split())
            check(all(s in text for s in (d['review_required'],d['observations'])),text[-420:])
    for path in pictures(results):
        check(path.stat().st_size>1000,str(path))
    with pdf.open(REPORT/'comparisons.pdf') as doc:
        check(len(doc)==len(PAIRS),'comparison count')
    print(f'{len(records)} parts, {len(results)} projects, {sum(len(d["blocks"]) for d,*_ in results)} blocks verified.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--redraw',action='store_true',help='Regenerate all pilot images')
    parser.add_argument('--check',action='store_true',help='Compare the current sources and saved files without writing')
    args=parser.parse_args()
    results=load()
    records=build(results,write=not args.check)
    paths=list(pictures(results))
    recipe=key([[d for d,*_ in results],digest(Path(__file__).parent/'drawing/working.py'),
                digest(ROOT/'boards/presentation/sheet/working.py'),
                digest(Path(__file__).parent/'categories/working.py'),
                digest(ROOT/'config/functional_blocks/categories.yaml'),
                [digest(base/'mcp_assets/schematic/sheets.pdf') for _,base,*_ in results]])
    ledger=REPORT/'outputs.json'
    old=json.loads(ledger.read_bytes()) if ledger.exists() else {}
    def hashes():
        return {p.relative_to(ROOT).as_posix():digest(p) for p in paths if p.exists()}
    prior=hashes()
    for file,h in prior.items():
        if file in old.get('images',{}) and old['images'][file]!=h:
            raise ValueError('Edited generated picture. Reconcile before rebuilding '+file)
    if args.check:
        check(old==dict(recipe=recipe,images=prior),'inputs or pictures changed')
    else:
        for d,base,*_ in results:
            save(base/'analysis/functional_blocks.yaml',d)
        if args.redraw or old.get('recipe')!=recipe or len(prior)!=len(paths):
            render(results)
            print('Redrew pilot sheets.')
        else:
            print('Skipped unchanged drawings.')
    from .harvest.working import publish_harvest
    publish_harvest(results, WAVE_A, write=not args.check)
    from .population.working import populate
    from .web.working import publish
    populate(results,records,write=not args.check)
    from .navigation.working import publish_navigation
    publish_navigation(records,write=not args.check)
    publish(results,write=not args.check)
    verify(results,records)
    if not args.check:
        save(ledger,json.dumps(dict(recipe=recipe,images=hashes()),indent=2)+'\n')


if __name__=='__main__':
    main()

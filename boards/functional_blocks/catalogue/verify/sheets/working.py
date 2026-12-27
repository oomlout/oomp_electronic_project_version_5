"""Exercise each populated page in the actual offline block comparison."""
from collections import defaultdict
from ...ledger.working import check


def targets(d):
    pages={int(p['page']) for p in d['evidence']['sheets']}
    seen=set()
    samples=[]
    missing={c['placement']['reference'] for c in d['evidence'].get('recovered_placements',{}).get('changes',[])}
    for i,b in enumerate(d['blocks']):
        points=defaultdict(list)
        for r in [b['primary'],*b['supporting']]:
            for p in d['components'][r]['placements']:
                if p.get('at_mm'):
                    n=int(p['page'])
                    check(n in pages,'unknown schematic sheet '+str(n))
                    points[n].append(p['at_mm'])
        recovered=missing.intersection([b['primary'],*b['supporting']])
        if points.keys()-seen or recovered:
            missing.difference_update(recovered)
            samples.append((i,dict(points)))
            seen.update(points)
    check(not missing,'unexercised recovered locations')
    return pages,seen,samples


def exercise(d,page):
    pages,seen,samples=targets(d)
    # A hierarchy root or a mechanical sheet might have no components.
    available=page.evaluate("""async () => Promise.all(Object.entries(window.pictures[window.board]).map(
        async ([n,[w,h,src]])=>{
            const img=new Image();
            img.src='data:image/webp;base64,'+src;
            await img.decode();
            return [+n,w,h,img.naturalWidth,img.naturalHeight];
        }))""")
    check({v[0] for v in available}==pages,'incomplete embedded sheet set')
    check(all(min(row[1:])>0 for row in available),'empty sheet')
    by_page={n:(w,h) for n,w,h,*_ in available}
    opened=[]
    if len(pages)>1:
        panel=page.locator('#sheets')
        panel.locator('summary').click()
        for n in sorted(pages):
            button=panel.locator(f'button[data-page="{n}"]')
            button.click()
            page.wait_for_function('''n=>{
                const img=document.querySelector("#sheets img");
                return img.complete && img.naturalWidth>0 &&
                    img.getAttribute("src")==="data:image/webp;base64,"+window.pictures[board][n][2] &&
                    img.alt.startsWith("Sheet "+n+" of ");
            }''',arg=n,timeout=9000)
            check(button.get_attribute('aria-pressed')=='true','selected sheet')
            opened.append(n)
        panel.locator('summary').click()
    outside=[]
    for i,points in samples:
        actual=page.evaluate("""i=>{
          const card=document.querySelectorAll('article')[i];
          card.focus({preventScroll:true}); card.click();
          document.querySelector('#compareButton').click();
          return [...document.querySelectorAll('#left svg image')].map(img=>{
            const svg=img.ownerSVGElement;
            const n=Number(svg.previousElementSibling.textContent.split(' ')[1]);
            const embedded=window.pictures[window.board][n];
            return [n,img.getAttribute('href')==='data:image/webp;base64,'+embedded[2],
                [...svg.querySelectorAll('circle')].map(c=>[Number(c.getAttribute('cx')),Number(c.getAttribute('cy'))])];
          });
        }""",i)
        check([n for n,_,_ in actual]==list(points),'wrong sheet in comparison')
        for n,correct,shown in actual:
            check(correct and shown==points[n],f'wrong schematic placement on page {n}')
            w,h=by_page[n]
            outside.extend([n,x,y] for x,y in shown if not (0<=x<=w and 0<=y<=h))
    return dict(opened=opened,images=sorted(pages),selected=sorted(seen),unpopulated=sorted(pages-seen),
                comparisons=len(samples),outside=outside)

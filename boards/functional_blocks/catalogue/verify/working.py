"""Reopen saved documents. Exercise local hover, navigation and comparison in Edge."""
import argparse, sys, time
from pathlib import Path
from urllib.parse import urlparse
import pymupdf
from PIL import Image
from ..ledger.working import D,ROOT,check,current,inventory,load,base,put,digest,utc
from ..viewer.working import WEB
from ...categories.working import levels
from mcp_server.functions.search_functional_blocks.working import working as search


def inspect(row,page,shots=False):
    k=row['short']
    data=current(row)
    check(data.get('rendered'),k+' awaiting output')
    for f,h in data['artifacts'].items():
        check(digest(ROOT/f)==h,'artifact '+f)
    folder=base(row)
    d=load(folder/'analysis/functional_blocks.yaml')
    pres=folder/'presentation'
    blocks=d['blocks']
    with Image.open(pres/'functional_blocks.png') as image:
        check(min(image.size)>750 and image.convert('L').getextrema()[0]<128,'empty drawing')
        image.load()
    with pymupdf.open(pres/'functional_blocks.pdf') as pdf:
        check(len(pdf)==max(1,(len(blocks)+5)//6),'pages')
        for i,b in enumerate(blocks):
            p=pdf[i//6]
            if d['evidence'].get('source_overlay') and not d['observations'].startswith(('Original Eagle','J10 DTR')):
                check('Converted sheet differs.' in p.get_text(),'clipped source notice')
            check(b['part_id'] in p.get_text(),'missing PDF ID '+b['id'])
            check({u for _,u in levels(b['design_path'])}<={l.get('uri') for l in p.get_links()},'PDF hierarchy')
    results=search(board=row['project_id'],limit=50)
    check(results['total']==len(blocks),'MCP board search')
    hits=results['items']
    while len(hits)<len(blocks):
        hits.extend(search(board=k,limit=50,offset=len(hits))['items'])
    check([(h['block'],h['part']) for h in hits]==[(b['id'],b['part_id']) for b in blocks],'search membership')
    errors=[]
    def error(exc):
        errors.append(str(exc))
    page.on('pageerror',error)
    from ..ledger.working import local_view
    view=pres/local_view(k)
    if view.name!='functional_blocks.html':
        check(digest(view)==digest(pres/'functional_blocks.html'),'short offline page differs')
    page.goto(view.as_uri())
    check(page.locator('article').count()==len(blocks),'interactive cards '+str(errors))
    check(page.evaluate('document.body.scrollWidth<=innerWidth'),'overflow')
    for i,b in enumerate(blocks):
        # Use a real pointer on every article. Snapshot the DOM in one round trip
        # so a long comparison does not issue six browser protocol calls per block.
        point=page.evaluate('''i=>{
            const item=document.querySelectorAll("article")[i];
            item.scrollIntoView({block:"nearest",behavior:"instant"});
            const box=item.getBoundingClientRect();
            return [box.left+box.width/2,box.top+box.height/2];
        }''',i)
        page.mouse.move(*point)
        def snapshot():
            return page.evaluate('''i=>{
                const item=document.querySelectorAll("article")[i];
                return [item.matches(":hover") && item.className==="active",
                    document.querySelector("#detail .path")?.innerText,
                    document.querySelector("#detail .pcb .on")?.dataset.block,
                    Array.from(item.querySelectorAll("a"),a=>a.href)];
            }''',i)
        active,part,block,urls=snapshot()
        if not active or part!=b['part_id'] or block!=b['id']:
            page.locator('article').nth(i).hover(timeout=4500)
            active,part,block,urls=snapshot()
        check(active,'hover '+b['id'])
        check(part==b['part_id'],'selected ID')
        check(block==b['id'],'PCB highlight')
        check(set(urls)=={u for _,u in levels(b['design_path'])},'navigation URLs')
    if blocks:
        page.mouse.move(5,5)
        page.locator('article').first.focus()
        check(page.locator('#detail .path').inner_text()==blocks[0]['part_id'],'focus selection')
        page.locator('#compareButton').click()
        page.wait_for_function("document.querySelector('#right .path')||document.querySelector('#choices').textContent.includes('Single example')",timeout=8000)
        check(page.locator('#left .path').inner_text()==blocks[0]['part_id'],'comparison selection')
        if d['evidence']['sheets']:
            check(page.locator('#left svg image').count()>0,'missing schematic')
        if shots:
            page.locator('#compare').scroll_into_view_if_needed()
            page.evaluate("document.querySelector('#compare').scrollIntoView()")
            page.screenshot(path=str(ROOT/f'data_not_in_git/blocks_review/{k}_comparison.png'))
    extra={}
    if row['wave']=='L':
        from .sheets.working import exercise
        extra['sheet_checks']=exercise(d,page)
    page.remove_listener('pageerror',error)
    check(not errors,str(errors))
    return dict(short=k,artifacts=data['artifacts'],hover=len(blocks),search=len(hits),checked=utc(),**extra)


def ready(batch,rows):
    from ..ledger.working import hash_object
    flag=D/'ready'/(batch+'.json')
    if not flag.exists() or not (D/'contacts'/(batch+'.png')).exists():
        return False
    return load(flag)=={r['short']:hash_object(current(r)['artifacts']) for r in rows if r['batch']==batch}


def main():
    sys.path.insert(0,str(ROOT/'data_not_in_git/blocks_review/browser_deps'))
    from playwright.sync_api import sync_playwright
    p=argparse.ArgumentParser()
    p.add_argument('batch',nargs='+')
    p.add_argument('--shots',action='store_true')
    p.add_argument('--follow',action='store_true',help='Wait for each batch contact sheet while the lead builds')
    p.add_argument('--unchanged',action='store_true',help='Skip boards whose last passed check still matches every file')
    args=p.parse_args()
    rows,*_=inventory()
    failed=[]
    with sync_playwright() as pw:
        browser=pw.chromium.launch(channel='msedge',headless=True)
        page=browser.new_page(viewport=dict(width=1200,height=840))
        page.set_default_timeout(8500)
        last=None
        for r in rows:
            if not {r['batch'],r['wave'],r['short']}.intersection(args.batch):
                continue
            try:
                if args.follow and last!=r['batch']:
                    last=r['batch']
                    until=time.monotonic()+1200
                    while not ready(last,rows) and time.monotonic()<until:
                        time.sleep(5)
                    if not ready(last,rows):
                        raise TimeoutError('Batch '+last+' has no matching index receipt')
                    time.sleep(1)
                prior=D/'checks'/(r['short']+'.json')
                if args.unchanged and prior.exists() and load(prior)['artifacts']==current(r)['artifacts']:
                    if all(digest(ROOT/f)==h for f,h in current(r)['artifacts'].items()):
                        print(r['short'],'same verified artifacts',flush=True)
                        continue
                result=inspect(r,page,args.shots)
                put(D/'checks'/(r['short']+'.json'),result)
                print(r['short'],result['hover'],'hovers',flush=True)
            except Exception as exc:
                import traceback
                traceback.print_exc(limit=3)
                put(D/'errors'/(r['short']+'-viewer.txt'),traceback.format_exc())
                page.close()
                page=browser.new_page(viewport=dict(width=1200,height=840))
                page.set_default_timeout(8500)
                failed.append(r['short'])
                if isinstance(exc,TimeoutError):
                    break
        browser.close()
    check(not failed,failed)


if __name__=='__main__':
    main()

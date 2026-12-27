"""Exercise the GitHub Pages copy in an isolated loopback site. No network publication."""
import os, sys, threading, tempfile, time
from pathlib import Path
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from functools import partial
from unittest.mock import patch
from tools import package_pages
from ..ledger.working import ROOT,D,inventory,base,check,put,digest,utc


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args):
        pass


def main():
    work=ROOT/'data_not_in_git/blocks_review'
    sys.path.insert(0,str(work/'browser_deps'))
    from playwright.sync_api import sync_playwright
    start=time.monotonic()
    rows,old,_=inventory()
    with tempfile.TemporaryDirectory(dir=work) as scratch:
        site=Path(scratch)/'site'
        with patch.object(package_pages.shutil,'copyfile',os.link):
            package_pages.package(site)
        total=sum(p.stat().st_size for p in site.rglob('*') if p.is_file())
        check(total<=package_pages.LIMIT,total)
        server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=scratch))
        threading.Thread(target=server.serve_forever,daemon=True).start()
        root='http://127.0.0.1:'+str(server.server_port)+'/site/'
        items=[]
        try:
            with sync_playwright() as pw:
                browser=pw.chromium.launch(channel='msedge',headless=True)
                page=browser.new_page(viewport={'width':1200,'height':820})
                page.set_default_timeout(12000)
                errors=[]
                page.on('pageerror',lambda exc:errors.append(str(exc)))
                page.on('response',lambda r:errors.append(str(r.status)+' '+r.url) if not r.ok else None)
                examples=['abac98','18cbbd','4bd1af','59779d','d42e21']
                for k in ('42ad79','f1cf7e','1a3356'):
                    if (D/'web'/(k+'.js')).exists():
                        examples.append(k)
                multi=[r['short'] for r in rows if r['wave']=='L' and (D/'web'/(r['short']+'.js')).exists()]
                if multi:
                    examples.append(max(multi,key=lambda k:(D/'web'/(k+'.sheet.js')).stat().st_size))
                for k in examples:
                    r=next(x for x in rows+old if x['short']==k)
                    rel='parts/'+r['project_id']+'/functional_blocks.html'
                    check(page.goto(root+rel).ok,k)
                    if k=='d42e21':
                        check(page.locator('#diagram').count()>0,k)
                    else:
                        check((site/rel).stat().st_size<1500,'loader size')
                        page.locator('article').first.hover()
                        page.locator('#compareButton').click()
                        page.wait_for_function("document.querySelector('#right .path')||document.querySelector('#choices').textContent.includes('Single example')")
                        check(page.locator('#left svg image').count()>0,'schematic')
                        if k in multi:
                            from ..verify.sheets.working import exercise
                            from ..ledger.working import load
                            check(len(exercise(load(base(r)/'analysis/functional_blocks.yaml'),page)['images'])>1,
                                  'expected multiple hosted sheets')
                    items.append(k)
                compact=None
                for r in rows:
                    path=site/'parts'/r['project_id']/'board_explorer.html'
                    if not path.is_file():
                        continue
                    with path.open('rb') as stream:
                        if b'Opening board explorer' not in stream.read(300):
                            continue
                    check(page.goto(root+path.relative_to(site).as_posix()).ok,'compressed explorer')
                    page.wait_for_selector('#part-list',state='attached')
                    check('Opening board explorer' not in page.title(),'gzip payload did not load')
                    compact=r['short']
                    break
                browser.close()
                check(not errors,errors)
        finally:
            server.shutdown()
            server.server_close()
        stats=dict(checked=utc(),duration_s=round(time.monotonic()-start,2),bytes=total,limit=package_pages.LIMIT,
                   hosted_boards=items,compressed_explorer=compact,viewer_sha256=digest(site/'functional_blocks/catalogue/viewer.js'),
                   loaders=len(list((D/'web/loaders').glob('*.html'))))
        put(D/'site_check.json',stats)
        print(stats)


if __name__=='__main__':
    main()

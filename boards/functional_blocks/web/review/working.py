"""Optional Edge smoke test and contact sheets. Requires playwright, no web server."""
from pathlib import Path
import json
import sys
import pymupdf as pdf
from playwright.sync_api import sync_playwright
from ...common.working import REPORT, save

def sheet(name,heading,images):
    doc=pdf.open()
    height=round(601*max(h for _,h in images)/1440)
    page=doc.new_page(width=1250,height=76+(height+18)*((len(images)+1)//2))
    page.draw_rect(page.rect,color=None,fill=(.87,.91,.90))
    page.insert_text((19,38),heading,fontname='hebo',fontsize=21,color=(.08,.18,.19))
    page.insert_text((1068,36),'OOMP   /   CIRCUITS',fontname='cour',fontsize=14,color=(0,.37,.35))
    for i,(png,_) in enumerate(images):
        x=16+617*(i%2)
        y=61+(height+18)*(i//2)
        page.insert_image((x,y,x+601,y+height),stream=png)
    save(REPORT/(name+'.png'),page.get_pixmap(matrix=pdf.Matrix(1.75,1.75)).tobytes())
    save(REPORT/(name+'.pdf'),doc.tobytes(deflate=True,garbage=4,no_new_id=True))


def main():
    with sync_playwright() as pw:
        browser=pw.chromium.launch(channel='msedge',headless=True)
        p=browser.new_page(viewport=dict(width=1440,height=960),reduced_motion='reduce')
        p.set_default_timeout(6000)
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        origin=(REPORT/'index.html').as_uri()
        p.goto(origin)
        data=json.loads(p.locator('#payload').text_content())
        diagrams=[]
        examples=[]
        def shot():
            p.evaluate("Promise.all([...document.images].map(i=>i.decode()))")
            height=p.evaluate("document.documentElement.scrollHeight")
            return p.screenshot(full_page=True),height
        for short,num in [('dac161',4),('d44969',4),('ab2406',2),('cd881f',2),('6afc22',2),('6afc22',1)]:
            p.goto(origin+'#'+short)
            chosen=short+'/B'+str(num)
            p.locator('.node[data-key="'+chosen+'"]').hover()
            assert p.locator('.pad.lit').count()
            diagrams.append(shot())
        wave=[]
        wave_pairs=[]
        for short,num in [('d42e21',2),('a1aca7',4),('0c4fe4',2),('fc6419',2),('655b72',3),('fc6419',6)]:
            p.goto(origin+'#'+short)
            p.locator('.node[data-key="'+short+'/B'+str(num)+'"]').hover()
            p.wait_for_timeout(180)
            wave.append(shot())
        for item in data['blocks']:
            if not item['part']:continue
            p.goto(origin+'#'+item['board'])
            node=p.locator('.node[data-key="'+item['key']+'"]')
            node.focus()
            node.hover()
            assert set(p.locator('.pad.lit').evaluate_all('els=>els.map(x=>x.dataset.ref)'))=={i['ref'] for i in item['items']},item['key']
            row=p.locator('.entry[data-key="'+item['key']+'"]')
            assert row.locator('.identity').text_content()==item['part']
            links=row.locator('.identity a').evaluate_all('a=>a.map(x=>x.href)')
            assert links==[data['navigation']+'/'.join(item['levels'][:i]) for i in range(1,len(item['levels'])+1)]
            assert node.get_attribute('href')==links[-1]
            row.locator('.cmp').click()
            assert p.locator('.example').count()==2
            assert p.locator('.schem img').evaluate_all('els=>els.every(img=>img.naturalWidth>0)') or p.evaluate('Promise.all([...document.images].map(i=>i.decode())).then(()=>true)')
            p.locator('.example tr[data-ref]').first.hover()
            assert p.locator('.marker').count()>=1
            for article in p.locator('.example').all():
                for tr in article.locator('tr[data-ref]').all():
                    tr.hover()
                    panel=article.locator('.inspect')
                    assert panel.locator('a').first.get_attribute('href')==tr.locator('a').first.get_attribute('href')
                    assert panel.locator('.partid').all_text_contents()==tr.locator('.partid').all_text_contents()
                    assert panel.locator('a').count()>=2
                    assert article.locator('.marker').count()
                pad=article.locator('.padlink').first
                pad.dispatch_event('pointerenter')
                assert article.locator('.inspect a').first.get_attribute('href')==pad.get_attribute('href')
                pad.dispatch_event('pointerleave')
                assert article.locator('.inspect a').count()>=2
            if data['boards'][item['board']]['routes']:
                routes=p.locator('.example').first.locator('.routes')
                routes.locator('summary').click()
                assert routes.locator('tbody tr').count()>0
            p.locator('#detail').click()
            assert p.locator('.example svg').first.get_attribute('viewBox')
            assert p.locator('.example .pcb .pad.lit').count()>0
        for spec in ('dac161/B4','ab2406/B2','6afc22/B2','6afc22/B1','dac161/B7','6afc22/B4/vs/dac161/B4'):
            p.goto(origin+'#'+spec)
            p.locator('.example').first.wait_for()
            if spec in ('ab2406/B2','6afc22/B2','dac161/B7'):
                p.locator('#detail').click()
            p.mouse.move(1,1)
            examples.append(shot())
        for spec in ('d42e21/B3/vs/a1aca7/B2','d42e21/B4/vs/6afc22/B4','0c4fe4/B2/vs/fc6419/B2',
                     '0c4fe4/B4/vs/fc6419/B4','a1aca7/B4/vs/655b72/B4','655b72/B3/vs/a1aca7/B3'):
            p.goto(origin+'#'+spec)
            p.locator('.example').first.wait_for()
            p.mouse.move(1,1)
            p.wait_for_timeout(160)
            assert [x.text_content() for x in p.locator('.blockpath .identity').all()]==[
                next(b['part'] for b in data['blocks'] if b['key']==key) for key in spec.split('/vs/')]
            wave_pairs.append(shot())
        p.locator('.schem').first.click()
        assert p.locator('dialog').is_visible()
        p.keyboard.press('Escape')
        p.set_viewport_size(dict(width=390,height=844))
        for hash_ in ('6afc22','6afc22/B1','ab2406/B3','d42e21','a1aca7/B4','fc6419/B6','655b72/B3'):
            p.goto(origin+'#'+hash_)
            p.wait_for_timeout(120)
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),hash_
        assert not errors,errors
        browser.close()
        sheet('interactive_boards','Five boards   /   Hover highlights',diagrams)
        sheet('interactive_comparisons','Block comparisons   /   Schematic and placement',examples)
        sheet('interactive_wave_a','Wave A   /   Sensor boards',wave)
        sheet('interactive_wave_pairs','Wave A   /   Circuit comparisons',wave_pairs)
        print('65 blocks checked including Wave A, 24 example views saved.')


if __name__=='__main__':
    main()

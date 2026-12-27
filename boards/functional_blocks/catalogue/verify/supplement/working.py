"""Check runtime MCP unit details and render each restored place from the real PDF."""
from ...ledger.working import D,inventory,load,base,digest,check,put,utc
from ...recovery.shield.working import CASES as SHIELDS
from ...recovery.units.working import CASES as UNITS
from mcp_server.schematic.images.working import view
from mcp_server.schematic.working import load as lookup
from mcp_server.schematic.query.working import component
from hashlib import sha256
import io
from PIL import Image


def test(row):
    folder=base(row)
    source=folder/'mcp_assets/schematic/netlist.json'
    before=digest(source)
    doc=load(folder/'analysis/functional_blocks.yaml')
    report,_=lookup(folder)
    paths=[]
    for change in doc['evidence'].get('recovered_placements',{}).get('changes',[]):
        p=change['placement']
        r=p['reference']
        s=component(report,r)
        check(s['placements']==doc['components'][r]['placements'] and p['page'] in s['pages'],r+' lost location')
        png,info=view(folder,sheet=p['page'],reference=r,unit=p['unit'],span_mm=50)
        with Image.open(io.BytesIO(png)) as img:
            low,high=img.convert('L').getextrema()
            check(high-low>60,'blank excerpt')
        x,y,w,h=info['region_mm']
        a,b=p['at_mm']
        check(x<=a<=x+w and y<=b<=y+h,'wrong region')
        paths.append(dict(ref=r,page=p['page'],unit=p['unit'],image_sha256=sha256(png).hexdigest()))
    grounds=[]
    for change in doc['evidence'].get('grounded_shields',{}).get('changes',[]):
        s=component(report,change['ref'])
        check(s.get('source_ground_connection')==change,'missing ground details')
        check([p['net'] for p in s['pins'] if p['pin']=='S1']==[None],'raw XML status')
        grounds.append(change['ref'])
    check(paths or grounds,'no recovery verified')
    check(before==digest(source),'unexpected cache write')
    return dict(images=paths,ground=grounds,netlist=before)


if __name__=='__main__':
    results={r['short']:test(r) for r in inventory()[0] if r['short'] in UNITS or r['short'] in SHIELDS}
    check(len(results)==10,'missing test case')
    print(len(results),sum(len(r['images'])for r in results.values()),sum(len(r['ground'])for r in results.values()))
    put(D/'reviews/L-mcp.json',dict(checked=utc(),boards=results))

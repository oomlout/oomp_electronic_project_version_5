"""Independent on-disk checks of final local output and the two sets of OOMP links."""
from collections import Counter
from pathlib import Path
from urllib.parse import unquote
import re,traceback
from PIL import Image
from kicad_agents import kicad_sexpr as sx
from boards.ingestion.collect.catalogue import CONFIG,ROOT,load,read,checksum,require
from boards.ingestion.collect.transfer import utc,authored
from boards.ingestion.sources.working import verify as original
from boards.ingestion.source_check.working import inspect
from .intake import RUN,put,sha
from .report import cell,rel


def inspect_files(row,build):
    name=row['id']
    board=ROOT/'parts'/name
    n=board/'oomp_normalized'
    config=ROOT/CONFIG/name
    match=load(RUN/'match'/(row['key']+'.json'))
    inspect(ROOT,name)
    require(sha(authored(config))==row['authored'],'Definition drift')
    manifest=read(config/'original/source_manifest.yaml')
    require(checksum(config/'original/source_manifest.yaml')==row['manifest'],'Source manifest drift')
    original(n/'original',manifest)
    require(not build['issues'] and build.get('reference') and build.get('pcb') and build.get('schematic'),'Review build evidence')
    linked=n/'oomp'
    for file,digest in load(board/'data_not_in_git/linked.json')['files'].items():
        require(checksum(n/file)==digest,'Changed linked artifact '+file)
    require(checksum(linked/'matches.json')==match['matches'] and checksum(linked/'validation.json')==build['validation'],'Proof drift')
    validation=load(linked/'validation.json')
    require(validation['status']=='passed','Unverified KiCad project')
    md=load(linked/'matches.json')
    require(md['pcb_sha256']==checksum(n/'original_converted/working.kicad_pcb'),'PCB changed since match')
    expected={k:v['oomp_id'] for k,v in md['references'].items() if v['accepted']}
    counts={}
    for file,tag in [('working.kicad_pcb','footprint'),('working.kicad_sch','symbol')]:
        cad=sx.parse((linked/file).read_text('utf-8-sig'))
        links={}
        for item in sx.children(cad,tag):
            code=sx.property_value(item,'OOMP_ID')
            if not code:continue
            ref=sx.property_value(item,'Reference')
            require(links.setdefault(ref,code)==code,'Conflicting OOMP_ID '+ref)
        require(links==expected,'OOMP_ID mismatch in '+file)
        counts[tag]=len(links)
    conversion=load(linked/'conversion_report.json')
    reasons=Counter(v.get('reason') for v in conversion['footprints'] if v.get('oomp_id') and v.get('reason'))
    for f in ('working.kicad_pro','libraries/OOMP.kicad_sym','fp-lib-table','sym-lib-table','model_references.json'):
        require((linked/f).stat().st_size>0,'Missing KiCad dependency '+f)
    media=n/'presentation'
    for f in ('board_explorer.html','ibom.html','board_reference.pdf','contact_sheet.pdf'):
        require((media/f).stat().st_size>512,'Missing reference output '+f)
    for f in ('layers.json','routing.json','schematic/netlist.json','schematic/sheets.pdf'):
        require((n/'mcp_assets'/f).stat().st_size>0,'Empty MCP asset '+f)
    links=[]
    for doc in ('README.md','README_AI.md'):
        for href in re.findall(r'\]\((oomp_normalized/[^)]+)\)',(board/doc).read_text('utf8')):
            f=board/unquote(href.split('#')[0])
            if not f.exists():links.append(href)
    require(not links,'Broken file links '+str(links[:2]))
    images=[p for p in media.rglob('*')if p.suffix in ('.png','.webp')]
    for p in images:
        with Image.open(p)as image:image.verify()
    pending=load(board/'data_not_in_git/published_sha256.json').get('render_pending')
    require(pending,'Missing queued render')
    return dict(key=row['key'],id=name,accepted=len(expected),links=counts,models=build['models'],
        mcp_views=build['pcb']['views'],images=len(images),pdfs=len(list(media.rglob('*.pdf'))),footprint_skips=reasons,
        substitutions=conversion['summary'],netlist_nets=validation['netlist_nets'],checked=utc())


def main():
    rows=load(RUN/'intake.json')
    checked=[]
    errors=[]
    for key,row in rows.items():
        path=RUN/'build'/(key+'.json')
        if not path.exists():continue
        build=load(path)
        if build['status']!='ok':continue
        receipt=RUN/'verified'/path.name
        try:
            if receipt.exists() and load(receipt).get('build')==checksum(path):
                data=load(receipt)
            else:
                data=inspect_files(row,build)
                data['build']=checksum(path)
                put(receipt,data)
            checked.append(data)
        except Exception as exc:
            put(RUN/'errors'/(key+'-verify.log'),traceback.format_exc())
            errors.append(dict(key=key,id=row['id'],error=str(exc)))
            print(key,repr(exc)[:250],flush=True)
    totals={k:sum(r[k] for r in checked)for k in ('accepted','images','pdfs','mcp_views','netlist_nets')}
    for k in ('models','links','substitutions','footprint_skips'):
        counts=Counter()
        for r in checked:counts.update(r[k])
        totals[k]=counts
    put(RUN/'verification.json',dict(utc=utc(),totals=totals,checked=checked,errors=errors))
    print(len(checked),'verified',len(errors),'errors',totals,flush=True)


if __name__=='__main__':main()

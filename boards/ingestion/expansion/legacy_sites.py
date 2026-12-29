"""Three source-specific differences between cached terminals and placed hardware."""
from kicad_agents import kicad_sexpr as sx

CASES={
 '273d57':('617359237cfa3eee76d646315910508d05d208014b3ce0f5ec5a0e5545bdfc79','1faacb9ddf34ec86504d236a53ad9a5d4ebc157d95fe070b5699504a6440bce7'),
 '1774f1':('040eb235a1fd657d04648d8308b2fc001a54c2391fc3ddd38fd9c1ed97dfb52d','8c1fe6074b0c61a5d638afba7851be5cd5651f07a3a6bc2ced22530785ccfb41'),
 'cd8385':('ec20693517c34410ce621f2e1d7255ba6140cec6c1104e2e5ac235da7dc36b79','fc07487d7d28a453005e821ad922a074c44c89eb435f300ca296cd35b320dfe0'),
}


def require(value):
    if not value:raise ValueError('Recheck historical unit or mechanical evidence')


def pads_for(board,ref):
    matches=[fp for key in ('module','footprint') for fp in sx.children(board,key)
             if any(p[1].lower()=='reference' and p[2]==ref
                    for p in sx.children(fp,'fp_text')+sx.children(fp,'property'))]
    require(len(matches)==1)
    return sx.children(matches[0],'pad')


def reconcile(short,manifest,original,layout,symbols,bom,spec,solitary):
    hashes={f['path']:f['sha256'] for f in manifest['files']}
    require((hashes.get('working.kicad_pcb'),hashes.get('working.sch'))==CASES[short])
    src=sx.parse(original.read_text('utf-8-sig'))
    dst=sx.parse(layout.read_text('utf-8-sig'))
    by={s['reference']:s for s in symbols}
    if short=='273d57':
        switch=by['SW1']
        require(switch['value']=='SW_DPDT_x2' and [x['unit'] for x in switch['placements']]==['1'])
        require(all(sorted(p[1] for p in pads_for(board,'SW1'))==['1','2','3'] for board in (src,dst)))
        unused=[p for p in switch['pins'] if p['unit']=='B']
        require(sorted(p['pin'] for p in unused)==['4','5','6'] and all(p['net'] is None for p in unused))
        keep=[p for p in switch['pins'] if p['unit']=='A']
        require(len(keep)==3 and len(switch['pins'])==6)
        desc='Only switch unit A is placed. Unit B exists in the symbol library only. Check the switch footprint before assembly.'
        return [dict(s,pins=keep) if s is switch else s for s in symbols],{},dict(omitted_library_pins=unused,reason=desc)
    holes=short=='1774f1'
    refs=['J17','J18','J19','J20'] if holes else ['P99']
    desc='Non-plated 3.2 mm mounting hole.' if holes else 'OSHW logo artwork with no conductive pads.'
    mechanical={}
    netmap=solitary(original)
    for ref in refs:
        require(sum(s['reference']==ref for s in symbols)==1)
        pins=by[ref]['pins']
        require(len(pins)==1 and pins[0]['pin']=='1' and pins[0]['net'].startswith('unconnected-('+ref+'-'))
        a,b=pads_for(src,ref),pads_for(dst,ref)
        if holes:
            require(len(a)==len(b)==1 and netmap.get('Net-('+ref+'-Pad1)')==(ref,'1'))
            for pad in (a[0],b[0]):
                require(pad[2]=='np_thru_hole' and sx.child(pad,'drill')[1:]==['3.2']
                        and sx.child(pad,'size')[1:]==['3.2','3.2'])
            require(not b[0][1] and not sx.child(b[0],'net'))
        else:
            require(by[ref]['value']=='OSHW_LOGO' and not a and not b)
        if ref in bom:mechanical[ref]=dict(bom[ref],reason=desc)
    if spec:
        require(not spec.get('units') and not spec.get('nested'))
        locations=[i for i,node in enumerate(spec['nodes']) if node[2]==refs]
        if locations:
            require(len(locations)==1)
            idx=locations[0]
            for edge in spec.get('edges',[]):
                require(idx not in edge[:2])
                for j in (0,1):edge[j]-=int(edge[j]>idx)
            spec['nodes'].pop(idx)
            spec['note']+=' '+', '.join(refs)+' — '+desc
    return [s for s in symbols if s['reference'] not in refs],mechanical,dict(reason=desc,references=refs)


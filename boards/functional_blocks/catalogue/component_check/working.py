"""Verify label-specific conflicts without modifying the cached BOM or the component library."""
from ..ledger.working import check,load,D,digest

REVISIT={'5e5245','db9d54','bb6eef','e20dae','c9636b','237f4c','caa9fc','e95960'}


RATINGS={'f4b591','01fa45','d0db7f','c6254f','7e0f2f','ac050a','7b2ae1','5b44ab'}
REVISIT.update(RATINGS)


def review_match(value,part):
    value=value.strip().upper()
    if part=='electronic_diode_schottky_sod_323_bat54w' and value in ('BAT60A','PMEG4005EJ'):
        return 'CAD specifies '+value+'. The BAT54W match is unsupported despite the shared SOD-323 package.'
    if part=='electronic_ferrite_bead_0603_600_ohm_500_milliamp' and value in ('FERRITE','FB','BEAD',''):
        return 'Ferrite value does not establish 600 ohm impedance or 500 mA current rating.'


    if part=='electronic_ferrite_bead_0603_600_ohm_500_milliamp':
        if value in ('FERITE 2.5K','FERRITE 2.5K'):
            return 'The design specifies a 2.5k ferrite. The 600 ohm match conflicts.'
        if value.startswith(('30\u03a9','30OHM','30 OHM','470\u03a9','470 OHM')):
            return 'The design specifies '+value.replace('\u03a9',' ohm')+'. The 600 ohm match conflicts.'
        if value=='600OHM/100MHZ':
            return 'The 600 ohm value does not establish a 500 mA rating. Verify the exact part against the device attributes.'


def corrected(k,state,doc,proof):
    folder=D/'repair/matches'/k
    prior=load(folder/'originals.json')
    old=load(folder/'prior.json')
    check(prior['project_id']==doc['project_id'] and digest(folder/'prior.json')==prior['analysis_sha256'],
          'original match audit changed')
    check(proof['prior_sha256']==prior['analysis_sha256'] and proof['partition_sha256']==state['analysis_sha256'],
          'reviewed match correction changed')
    check(proof['disposition']=='pass' and proof['design_reuse']=='pass','review the corrected component')
    check(set(prior['refs'])==set(proof['refs']),'match review scope')
    new=load(folder/'candidate.json')
    check(digest(folder/'candidate.json')==state['analysis_sha256'] and
          {k:v for k,v in old.items() if k!='components'}=={k:v for k,v in new.items() if k!='components'},
          'changes outside reviewed components')
    check(set(old['components'])==set(new['components']) and
          {r for r,c in old['components'].items() if new['components'][r]!=c}==set(prior['refs']),
          'unexpected match correction')
    check(load(folder/'public.json')=={b['id']:[b['part_id'],b['layout']] for b in doc['blocks']},
          'public identity changed during match correction')
    for r in prior['refs']:
        before=old['components'][r]
        now=doc['components'][r]
        check(before['oomp_id'] and now['candidate_id']==before['oomp_id'] and not now['oomp_id'] and
              now['match_warning']==review_match(before['value'],before['oomp_id']),'unsupported component match '+r)
    def terminals(d):
        return sorted((r,str(p['unit']),p['pin'],p['net'],p['leaf']) for r,c in d['components'].items() for p in c['pins'])
    check(terminals(old)==terminals(doc),'component correction changed terminal ownership')
    check(old['routing']==doc['routing'],'component correction changed routing')

"""Triage hardware licence evidence separately from permission to redistribute."""
import argparse
import hashlib
import json
import re
from pathlib import PurePosixPath as P
from .inventory import D,ROOT,RECEIPTS,read,put,all_rows,identities,receipt
from boards.definitions.working import identifier,update_inputs
from boards.ingestion.sources.working import verify
from kicad_agents.work_queue import queue_lock

RULES=[
 ('TAPR-OHL-1.0',r'^The TAPR Open Hardware License Version 1\.0 [(]May 25, 2007[)] Copyright 2007 TAPR'),
 ('CC-BY-SA',r'^Creative Commons Attribution-ShareAlike 3\.0 License '),
 ('CERN-OHL',r'CERN Open Hardware Licen[cs]e (?:Version |v)[12]'),
 ('Apache-2.0',r'Apache License\s+Version 2\.0'),
 ('MIT',r'Permission is hereby granted, free of charge, to any person obtaining a copy'),
 ('BSD',r'Redistribution and use in source and binary forms'),
 ('CC-BY-SA',r'creativecommons\.org/licenses/by-sa/|^(?:Creative Commons )?Attribution-ShareAlike 4\.0 International (?:={5,}|Public License\b)'),
 ('0BSD',r'^BSD Zero Clause License .*?Permission to use, copy, modify, and/or distribute this software for any purpose with or without fee is hereby granted\.'),
 ('WTFPL-2.0',r'^DO WHAT THE FUCK YOU WANT TO PUBLIC LICENSE Version 2, December 2004 .*?0\. You just DO WHAT THE FUCK YOU WANT TO\.'),
 ('CC-BY',r'creativecommons.org/licenses/by/|^Attribution 4\.0 International\s+={5,}'),
 ('GPL',r'GNU GENERAL PUBLIC LICENSE\s+Version [23]'),
 ('CC0',r'CC0 1\.0 Universal')]
RESTRICT=r'\bnon[- ]?commercial\b|no[- ]?derivatives|/by-(?:nc|nd)|(?:private|personal)[ -]use only|not licensed|all rights reserved.{0,30}hardware'

def notice(text):
    """Collect signals only. Do not turn a keyword match into release approval."""
    normalized=' '.join(text.split())
    tags=[kind for kind,pattern in RULES if re.search(pattern,normalized,re.I)]
    if (normalized.startswith('CC-BY-SA-4.0 Attribution-ShareAlike 4.0 International ')
        or 'The CC BY-SA 4.0 license applies to all hardware design files, documentation and all images.' in normalized):
        tags.append('CC-BY-SA')
    if normalized.startswith('This is free and unencumbered software released into the public domain.') and 'unlicense.org' in normalized:
        tags.append('Unlicense')
        normalized=normalized.replace('for any purpose, commercial or non-commercial, and by any means.', '')
    if 'KiCad libraries' in normalized:
        normalized=normalized.replace('free use of library data for commercial, closed, and non-commercial projects without restriction.', '')
    if 'GPL' in tags:
        normalized=normalized.replace("licensed for everyone's free use or not licensed at all.",'')
    # CC legal code excludes several rights with this wording. Preserve the
    # original and exclude only the exact standard clauses from the heuristic.
    if 'CC-BY' in tags or 'CC-BY-SA' in tags:
        normalized=re.sub(r'(?:Patent and trademark rights|Moral rights, such as the right of integrity,) are not licensed under this Public License','',normalized,flags=re.I)
    return tags,bool(re.search(RESTRICT,normalized,re.I))


def hardware_scope(repo,text):
    """Recognize explicit hardware lines only. Publication still needs a separate review."""
    vendor=repo.partition('/')[0].lower()
    if vendor not in ('olimex','electroniccats'):return None
    signals=set()
    for line in text.splitlines():
        line=re.sub(r'^[-*]\s+','',line.strip())
        if vendor=='electroniccats':
            if re.fullmatch(r'Hardware released under an? CERN Open Hardware Licen[sc]e v1\.2\. See the (?:LICENSE_HARDWARE|\[LICENSE_HARDWARE\]\(https://[^)]+\)) file for more information\.',line,re.I):
                signals.add('CERN-OHL-1.2')
            continue
        if re.fullmatch(r'Hardware is released under CERN Open Hardware Licence Version 2 - Strongly Reciprocal(?: https://spdx\.org/licenses/CERN-OHL-S-2\.0\.html|, all silkscreen credits to Olimex should remain;)?',line,re.I):
            signals.add('CERN-OHL-S-2.0')
        if re.fullmatch(r'Hardware(?:(?: design)? is (?:released under|with)| Licen[cs]ee? is) CERN (?:OHL|Open Hardware Licence) v1\.2(?: license)?',line,re.I):
            signals.add('CERN-OHL-1.2')
        if re.fullmatch(r'Hardware is released under Apache 2\.0 Licensee?',line,re.I):
            signals.add('Apache-2.0')
    return next(iter(signals)) if len(signals)==1 else None


def scope(item,text):
    flat=' '.join(text.split())
    if 'readme' in item['file'].lower():
        for line in text.splitlines():
            if line.strip() in {
                '* Open-Source and released under the [Creative Commons Attribution Share-Alike License](https://creativecommons.org/licenses/by-sa/4.0/).',
                'This work is licensed under a [Creative Commons Attribution-ShareAlike 4.0 International License](http://creativecommons.org/licenses/by-sa/4.0/)',
            }:
                return 'CC-BY-SA'
    if re.search(r'All hardware in this repository is licensed under (?:\[|Permissive )?CERN Open Hardware Licen[cs]e v2\]?\s*\(https://ohwr.org/cern_ohl_p_v2.pdf\)',flat,re.I):
        return 'CERN-OHL-P-2.0'
    if re.search(r'License for these files is \[CC-BY-SA\]\(https://creativecommons.org/licenses/by-sa/4.0/deed.en\)',flat,re.I):
        return 'CC-BY-SA'
    if 'readme' in item['file'].lower() and re.search(r'(?im)^#+ licen[cs]e\s*\nMIT\s*$',text):
        return 'MIT'
    return None

def inspect(v):
    k=v['proposed_id']
    p=ROOT/'config/part_details'/k/'working.yaml'
    info=read(p)
    folder=p.parent/'original'
    m=read(folder/'source_manifest.yaml')
    verify(folder,m)
    if (identifier(info)!=k or info['project_git_ref']!=v['revision_sha'] or m['upstream_commit']!=v['revision_sha']
        or m['upstream_design']!=P(v['path']).with_suffix('').as_posix()
        or info['project_github_url'].lower().rstrip('/')!='https://github.com/'+v['repository'].lower()):
        raise ValueError('Definition and inventory disagree')
    observed=[]
    for f in m['files']:
        if not f['path'].startswith('upstream/'):continue
        text=(folder/f['path']).read_text('utf-8-sig',errors='replace')
        tags,restricted=notice(text)
        if (restricted and v['repository'].lower().startswith('freetronics/')
            and 'readme' in f['path'].lower() and m['format']=='eagle'):
            flat=' '.join(text.split())
            # This sentence describes the installer, not a board distribution
            # grant. A separate project licence is still required.
            installer='EAGLE PCB design software is available from www.cadsoftusa.com free for non-commercial use.'
            for phrase in [installer,installer.replace('www.cadsoftusa.com','Autodesk')]:
                if phrase in flat:
                    tags,restricted=notice(flat.replace(phrase,''))
        observed.append(dict(file=f['path'],url=f['source_url'],sha256=f['sha256'],signals=tags,
                     restricted=restricted,heading=text.strip().split('\n')[0][:130]))
    keys=list(identities(m))+['id:'+k,'short:'+hashlib.md5(k.encode(),usedforsecurity=False).hexdigest()[:6]]
    return p,info,keys,observed

def assess(v,index,activate=False):
    path,info,keys,observed=inspect(v)
    matches={item:index[item] for item in keys if item in index and index[item]!=[v['proposed_id']]}
    tags={t for o in observed if 'readme' not in o['file'].lower() for t in o['signals']}
    # Hardware and software licences are separate sections in the Core Electronics notice.
    if v['repository'].split('/')[0].lower()=='coreelectronics':
        for item in observed:
            if 'license' not in item['file'].lower():continue
            text=(path.parent/'original'/item['file']).read_text('utf-8-sig')
            if re.search(r'Core Electronics hardware is released under \[Creative Commons Share-alike 4\.0 International\]\(https?://creativecommons\.org/licenses/by-sa/4\.0/\)',text):
                tags={'CC-BY-SA'}
                item['scope']='Hardware CC BY-SA 4.0'
    scopes=set()
    explicit=set()
    separate_software=False
    for item in observed:
        text=(path.parent/'original'/item['file']).read_text('utf-8-sig',errors='replace')
        evidence=scope(item,text)
        if 'readme' in item['file'].lower():
            hardware=hardware_scope(v['repository'],text)
            if hardware:
                item['hardware_scope']=hardware
                explicit.add(hardware)
            if re.search(r'(?im)^\s*[-*]?\s*(?:Software|Firmware)\b[^\n]{0,60}\b(?:GNU )?[AL]?GPL',text):
                separate_software=True
        if (v['repository'].lower()=='system76/launch' and P(v['path']).parent==P('pcb') and
            'The Launch PCB is licensed GPLv3 and can be viewed in the [pcb](./pcb/)' in ' '.join(text.split())):
            evidence='GPL-3.0-PCB'
        if evidence:
            item['scope']=evidence
            scopes.add(evidence)
    if scopes=={'GPL-3.0-PCB'} and tags=={'GPL'}:
        tags=scopes
    elif scopes=={'CERN-OHL-P-2.0'} and tags<= {'MIT','CERN-OHL','CC-BY-SA'}:
        tags=scopes
    else:tags.update(scopes)
    if len(explicit)==1:
        hardware=next(iter(explicit))
        # A pinned hardware-specific notice with the exact README version is
        # stronger scope evidence than a second repository-wide code licence.
        paired=(hardware=='CERN-OHL-1.2' and v['repository'].lower().startswith('electroniccats/')
                and any(re.fullmatch(r'upstream/\d+-licen[cs]e[_-]hardware(?:\.(?:md|txt))?',o['file'],re.I)
                        and o['signals']==['CERN-OHL'] and
                        re.match(r'^CERN Open Hardware Licen[cs]e v1\.2\b',o['heading'],re.I)
                        for o in observed))
        other=tags-({'GPL'} if separate_software or paired else set())
        supported={hardware}|({'CERN-OHL'} if hardware.startswith('CERN-OHL-') else set())
        if other<=supported:
            tags={hardware}
        else:tags.update(explicit)
    elif explicit:tags.update(explicit)
    from .scope_bank import find
    directory=path.parent/'original'
    from .public_hardware import provenance,decision
    manifest=read(directory/'source_manifest.yaml')
    public=provenance(v,manifest,observed)
    try:evidence=find(v['repository'],directory,manifest,observed)
    except ValueError as exc:
        if str(exc) not in ('Review split hardware notice','Review conflicting hardware notice'):raise
        evidence=None
        public['notice_review']=str(exc)
    if evidence:
        tags={evidence['licence']}
    previous=v.get('decision')
    error=decision(previous,v.get('error'),matches)
    if not error and previous=='hold':v.pop('error',None)
    if not error or previous=='local analysis':
        for item in keys:index.setdefault(item,[v['proposed_id']])
    record=dict(key=v['key'],board=v['proposed_id'],identities=keys,sources=observed,conflicts=matches,
                reason=error,release='requires scope and attribution check',public_hardware=public,observed_terms=sorted(tags))
    if evidence:record['hardware_evidence']=evidence
    put(D/'identity'/(v['key']+'.json'),record)
    if activate and previous!='local analysis':
        if not error:
            data=dict(key=v['key'],linked_cad=True,batch=v['batch'])
            if info.get('catalogue_expansion',data)!=data:raise ValueError('Prior batch conflict')
            inputs={'catalogue_expansion':data}
            if info.get('hardware_intake',public)!=public:raise ValueError('Authored hardware intake differs')
            inputs['hardware_intake']=public
            if evidence:
                if info.get('hardware_evidence',evidence)!=evidence:raise ValueError('Authored hardware evidence differs')
                inputs['hardware_evidence']=evidence
            if 'catalogue_expansion' not in info:update_inputs(path,inputs)
            v['decision']='local analysis'
        else:
            v.update(decision='hold',error=error)
        put(RECEIPTS/(v['key']+'.json'),v)
    return error

def review(rows,batch):
    index=json.loads((D/'baseline.json').read_bytes())
    for row in rows:
        if row['batch']>batch:break
        v=receipt(row)
        if not v.get('proposed_id'):continue
        if row['batch']<batch:
            if v.get('decision')=='local analysis' or row['batch']==1:
                prior=D/'identity'/(v['key']+'.json')
                history=json.loads(prior.read_bytes()) if prior.exists() else {}
                if history.get('identities') and history.get('board')==v['proposed_id'] and history.get('key')==v['key']:
                    keys=history['identities']
                else:
                    # Early receipts only kept the licence. Verify sources before migrating them.
                    _,_,keys,_=inspect(v)
                    put(prior,dict(history,key=v['key'],board=v['proposed_id'],identities=keys))
                for k in keys:
                    index.setdefault(k,[v['proposed_id']])
            continue
        try:
            reason=assess(v,index,activate=True)
            print(v['rank'],reason or 'local analysis',flush=True)
        except Exception as exc:
            print(v['rank'],type(exc).__name__,str(exc),flush=True)
            if v.get('decision')!='local analysis':
                put(RECEIPTS/(v['key']+'.json'),dict(v,decision='hold',error=str(exc)))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--batch',type=int,required=True)
    args=parser.parse_args()
    if args.batch<3:raise ValueError('First two batches are manually allocated')
    with queue_lock(D/'acquisition'):
        review(all_rows(),args.batch)

"""Collect licence leads from immutable evidence. Results never authorize publication."""
from pathlib import Path,PurePosixPath as P
from collections import Counter
from hashlib import sha256
import json,re
from boards.ingestion.sources.working import verify

MARK=re.compile(r'licen[cs]|cc[- _]?(?:by|sa|nc|zero|0)\b|creative.?commons|CERN[- ]?OHL|TAPR|copyleft|\b[la]?gpl\b|open.hardware|oshwa|SPDX|commercial|public domain|copyright|\bMIT\b|\bBSD\b|Attribution.Share|CC0|released under',re.I)
CAD=re.compile(r'^\s*(?:\((?:gr_text|text|comment|company|title|title_block)\b|Comment[1-9]|Title |Comp |<text\b|<description>|<attribute\s+name="(?:LICENSE|LICENCE|COPYRIGHT))',re.I)
def extract(text,kind):
    leads=[]
    if kind=='cad' and re.search(r'<eagle(?:\s|>)',text[:4096],re.I):
        # Only board and sheet text. Library descriptions refer to packages.
        for plain in re.finditer(r'<plain\b[^>]*>(.*?)</plain>',text,re.S):
            for elem in re.finditer(r'<text\b[^>]*>(.*?)</text>',plain[1],re.S):
                raw=elem[1]
                if len(raw)>10000 or not MARK.search(raw):continue
                line=1+text.count('\n',0,plain.start(1)+elem.start(1))
                leads.append([line,' '.join(raw.split())[:475]])
                if len(leads)==30:return leads
        return leads
    for i,line in enumerate(text.splitlines(),1):
        if len(line)>10000 or (kind=='cad' and not CAD.search(line)):continue
        if not MARK.search(line):continue
        s=' '.join(line.split())
        if s not in [r[1] for r in leads]:leads.append([i,s[:475]])
        if len(leads)>=30:break
    return leads

def collect(v):
    from .inventory import ROOT,read
    cfg=ROOT/'config/part_details'/v['proposed_id']
    orig=cfg/'original'
    m=read(orig/'source_manifest.yaml')
    if m['upstream_commit']!=v['revision_sha'] or m['upstream_design']!=P(v['path']).with_suffix('').as_posix():raise ValueError('Pin drift')
    verify(orig,m)
    result=[]
    for row in m['files']:
        name=row['path']
        if name.startswith('upstream/'):
            kind='docs' if 'readme' in name.lower() else 'notice'
        elif P(name).suffix.lower() in ('.sch','.brd','.kicad_pcb','.kicad_sch'):kind='cad'
        else:continue
        raw=(orig/name).read_bytes()
        text=raw.decode('utf-8-sig','replace')
        if kind=='notice' and not any(x in name.lower() for x in ['hardware','readme']):
            text=text[:700]
        result.append(dict(file=name,kind=kind,sha256=sha256(raw).hexdigest(),url=row['source_url'],lines=extract(text,kind)))
    return result

def run():
    from .inventory import D,all_rows,receipt,put
    rows=[]
    for i,row in enumerate(all_rows(),1):
        v=receipt(row)
        if v.get('decision')!='hold' or not re.search('licen|notice',v.get('error',''),re.I):continue
        data=dict(i=i,key=v['key'],repo=v['repository'],design=v['path'],revision=v['revision_sha'],reason=v['error'],evidence=[])
        if v.get('proposed_id'):
            try:data['evidence']=collect(v)
            except Exception as e:data['inspection_error']=str(e)
        rows.append(data)
        if len(rows)%50==0:print(i,len(rows),flush=True)
    first=D/'scope_review'/'leads.json'
    if not first.exists():put(first,rows)
    put(first.with_name('current_leads.json'),rows)
    print(len(rows),Counter('error' if 'inspection_error' in r else 'signal' if any(x['lines'] for x in r['evidence']) else 'unknown' for r in rows))

if __name__=='__main__':run()


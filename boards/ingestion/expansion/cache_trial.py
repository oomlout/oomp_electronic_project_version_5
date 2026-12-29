"""Test exact legacy symbol identities in isolation. Never publish a reconstructed cache."""
import re,hashlib,json,tempfile
from pathlib import Path,PurePosixPath as P
from .inventory import D,put
from .acquire import pinned_bytes,relative,quote
from kicad_agents.kicad_cli import find_kicad_cli

ROOT=D/'scope_review'
def payload(tree,n):
    relative(n)
    sha,size=tree['files'][n]
    url=f"https://raw.githubusercontent.com/{tree['repo']}/{tree['commit']}/"+quote(n)
    file=ROOT/'cached_symbols'/sha
    raw=pinned_bytes(url,sha,size,8388608,file if file.exists() else None)
    if not file.exists() and n.endswith('.lib'):put(file,raw)
    return raw

def defs(text):
    result={}
    for match in re.finditer(r'(?ms)^DEF[ \t]+(\S+)[ \t].*?^ENDDEF[ \t]*\r?$',text):
        section=match[0]
        parent=match[1].lstrip('~')
        for name in [parent]+[n for a in re.findall(r'(?m)^ALIAS[ \t]+(.+)$',section) for n in a.split()]:
            if name in result:raise ValueError('Duplicate symbol '+name)
            result[name]=(parent,section)
    return result

def examine(x,lib,project):
    sources={}
    missing={}
    resolved={}
    pieces={}
    def choose(ident):
        library,sep,name=ident.partition(':')
        if not sep or not name:return 'Unqualified legacy identifier'
        paths=[p for p in x['libraries'] if P(p).stem==library and p.lower().endswith('.lib')]
        if len(paths)>1:
            adjacent=[p for p in paths if P(p).parent==P(x['pcb']).parent]
            if len(adjacent)!=1 or len({project['files'][p][0] for p in paths})!=1:
                return 'Multiple project libraries'
            paths=adjacent
        if paths:t,n=project,paths[0]
        elif library+'.lib' in lib['files']:t,n=lib,library+'.lib'
        else:return 'Unknown library'
        if n not in sources:sources[n]=defs(payload(t,n).decode('utf-8-sig'))
        if name not in sources[n]:return 'Missing symbol in '+n
        base,raw=sources[n][name]
        if library=='power' and name=='+3.3V' and base=='+3V3' and t is lib:
            # This exact stock library exposes the second spelling as a property alias.
            # Keep the hidden global pin unchanged. The trial must still agree with copper.
            if not re.search(r'(?m)^X \+3V3 1 0 0 0 ',raw):return 'Unexpected power alias geometry'
            key=library+'_'+name
            block=re.sub(r'^DEF\s+\+3V3 ', 'DEF '+key+' ',raw)
            block=re.sub(r'(?m)^ALIAS[^\n]*\n','',block)
            block=re.sub(r'(?m)^F1 "\+3V3" ', 'F1 "+3.3V" ',block)
            pieces[key]=block
        key=library+'_'+base
        if key not in pieces:
            block=re.sub(r'^DEF(\s+)~?\S+',lambda m:'DEF'+m[1]+key,raw)
            block=re.sub(r'(?m)^ALIAS\s+(.+)$',lambda m:'ALIAS '+' '.join(library+'_'+alias for alias in m[1].split() if not (t is lib and library=='power' and base=='+3V3' and alias=='+3.3V')),block)
            pieces[key]=re.sub(r'(?m)^ALIAS[ \t]*\r?\n','',block)
        resolved[ident]=dict(repo=t['repo'],rev=t['commit'],file=n,blob=t['files'][n][0],name=name,base=base)
    for ident in x['used']:
        try:err=choose(ident)
        except Exception as exc:err=str(exc)[:180]
        if err:missing[ident]=err
    result=dict(key=x['key'],repo=x['repo'],path=x['pcb'],revision=x['rev'],missing=missing,candidates=resolved,original_cache=False)
    if missing:return result
    from boards.ingestion.legacy_board.working import upgrade as upgrade_board
    from boards.ingestion.legacy_schematic.working import upgrade as upgrade_sheet
    try:
        with tempfile.TemporaryDirectory(prefix='oomp-trial-') as tmp:
            d=Path(tmp)/'publish/original_converted'
            d.mkdir(parents=True)
            for ext in ['.kicad_pcb','.sch','.pro','.kicad_pro']:
                n=str(P(x['pcb']).with_suffix(ext))
                if n not in project['files'] and ext=='.kicad_pro':continue
                raw=payload(project,n)
                if ext=='.sch' and hashlib.sha256(raw).hexdigest()!=x['schematic_sha256']:raise ValueError('Sheet drift')
                (d/('working'+ext)).write_bytes(raw)
            cache='EESchema-LIBRARY Version 2.4\n#encoding utf-8\n'+'\n'.join(pieces.values())+'\n#End Library\n'
            (d/'working-cache.lib').write_text(cache,encoding='utf8',newline='\n')
            pcb=d/'working.kicad_pcb'
            source=Path(tmp)/'original.kicad_pcb'
            source.write_bytes(pcb.read_bytes())
            if b'(module ' in pcb.read_bytes():upgrade_board(pcb)
            result['comparison']=upgrade_sheet(d,find_kicad_cli(),source)
    except Exception as e:result['comparison_error']=str(e)[:256] or type(e).__name__
    return result

def run():
    lib=json.loads((ROOT/'kicad_5_1_7.json').read_bytes())
    if lib['repo']!='KiCad/kicad-symbols' or lib['commit']!='bf475af94877e8fd9cf80e667578ff61835e02bb':raise ValueError('Wrong release')
    for p in sorted((ROOT/'libraries').glob('*.json')):
        dest=ROOT/'trials2'/p.name
        if dest.exists():
            previous=json.loads(dest.read_bytes())
            if 'Multiple project libraries' not in previous['missing'].values():continue
            dest=ROOT/'same_blob'/p.name
            if dest.exists():continue
        x=json.loads(p.read_bytes())
        project=json.loads((ROOT/'library_trees'/x['repo']/(x['rev']+'.json')).read_bytes())
        if project['commit']!=x['rev'] or project['repo']!=x['repo']:raise ValueError('Project tree drift')
        result=examine(x,lib,project)
        put(dest,result)
        print(x['repo'],len(result['candidates']),len(result['missing']),result.get('comparison_error',''),flush=True)
if __name__=='__main__':run()


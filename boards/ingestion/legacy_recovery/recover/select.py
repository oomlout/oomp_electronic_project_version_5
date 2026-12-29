"""Resolve exact symbols without drawing, inferring or substituting any pin."""
from collections import defaultdict
from copy import deepcopy
from functools import lru_cache
from pathlib import Path
import os
import re
import sqlite3
import subprocess
from urllib.parse import unquote

from kicad_agents import kicad_sexpr as sx
from kicad_agents.kicad_cli import find_kicad_cli
from ..universal.index import DB,BASE,OUT,load,sha,require
from .sources import WORK

CLI=find_kicad_cli()


def execute(*args):
    res=subprocess.run([CLI,*map(str,args)],capture_output=True,timeout=60,
                       creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
    require(res.returncode==0,'KiCad rejected file '+(res.stderr or res.stdout).decode('utf8','replace')[-280:])
    return res.stdout


@lru_cache(maxsize=24)
def verified(path,digest):
    raw=Path(path).read_bytes()
    require(sha(raw)==digest,'Changed library '+path)
    return raw


@lru_cache(maxsize=22)
def blocks(path,digest):
    data=verified(path,digest).decode('utf-8-sig','surrogateescape')
    result={}
    section=None
    for line in data.splitlines():
        if line.startswith(('DEF ','DEF\t')):
            require(section is None,'Nested DEF')
            section=[line]
        elif section is not None:
            if line.strip():section.append(line)
            if line.strip()=='ENDDEF':
                text='\n'.join(section)
                result[sha(text.encode('utf8','surrogateescape'))]=section
                section=None
    require(section is None,'Truncated source')
    return result


def repo_name(r):
    return r['repository'].lower().removeprefix('https://github.com/').removesuffix('.git')


class Lookup:
    def __init__(self):
        self.db=sqlite3.connect(DB.as_uri()+'?mode=ro',uri=True)
        self.db.row_factory=sqlite3.Row

    @lru_cache(maxsize=1600)
    def rows(self,ident):
        return [dict(r) for r in self.db.execute(
            'select * from sources join symbols on symbols.source=sources.id where identifier in (?,?)',
            (ident,ident.replace(':','_')))]

    def choices(self,x,name,pcb):
        lib,sep,part=name.partition(':')
        qualified=[name] if sep else [n+':'+name for n in x['libraries'] if not n.endswith('-cache')]
        candidates=[]
        version=re.search(rb'pcbnew [^0-9]*([45]\.\d+\.\d+)',pcb[:256])
        release=version[1].decode() if version else ''
        series='5.' if sep else '4.'
        for i,ident in enumerate(qualified+([] if sep else [name])):
            for r in self.rows(ident):
                same=repo_name(r)==x['repo'].lower() and r['revision']==x['revision']
                kind=r['kind']
                if kind=='oomp':continue
                if not sep and kind=='legacy' and r['identifier']!=name:continue
                if r['identifier']!=ident and kind!='legacy':continue
                if kind=='library' and ':' in ident:continue
                if not sep and ident==name and not same:continue
                if same and kind in ('upstream','legacy','embedded','library'):
                    folder=unquote(r['url']).rpartition('/')[0]
                    adjacent=folder.endswith('/'+x['path'].rpartition('/')[0]) if '/'in x['path'] else False
                    rank=(0 if adjacent else 1,{'upstream':0,'legacy':1,'embedded':2,'library':3}[kind])
                elif kind in ('historical','installed'):
                    label=r['owner'].removeprefix('kicad-')
                    tier=0 if label==release else 1 if label.startswith(series) else 2
                    rank=(2,tier)
                elif sep and kind in ('upstream','legacy','embedded') and repo_name(r)==x['repo'].lower():
                    rank=(3,0)
                elif sep and kind in ('upstream','legacy','embedded'):
                    rank=(4,0)
                else:continue
                candidates.append(((i if ident!=name or sep else 0,*rank),r))
        require(candidates,'Missing definition '+name)
        best=min(score for score,r in candidates)
        options=[r for score,r in candidates if score==best]
        options.sort(key=lambda r:(r['owner'],r['path']),reverse=True)
        chosen=options[0]
        return dict(chosen,rank=best,requested=name,alternatives=len({r['digest'] for _,r in candidates}),
                    tied=len({r['digest'] for r in options}))


def flat(name):
    return name.replace(':','_')


def preserved_legacy(row):
    raw=blocks(row['path'],row['sha256'])[row['digest']]
    labels=[raw[0].split()[1].lstrip('~')]
    labels.extend(v for line in raw if line.split()[0]=='ALIAS' for v in line.split()[1:])
    source=row['identifier'] if row['kind']=='legacy' else row['name']
    require(source in labels,'Missing exact original '+source)
    target=flat(row['requested'])
    qualified=source==row['requested'] and ':' in source
    require(qualified or target.endswith(source),'Library nickname mismatch '+source)
    prefix='' if qualified else target[:-len(source)]
    lines=list(raw)
    if prefix or qualified:
        def rename(label):
            return flat(label) if qualified else prefix+label
        lines[0]=re.sub(r'^(DEF\s+~?)(\S+)',lambda m:m[1]+rename(m[2]),lines[0])
        for i,line in enumerate(lines):
            if line.split()[0]=='ALIAS':
                lines[i]='ALIAS '+' '.join(rename(key) for key in line.split()[1:])
    require([l for l in lines if l.startswith('X ')]==[l for l in raw if l.startswith('X ')],'Pin drift')
    return lines[0].split()[1].lstrip('~'),'\n'.join(lines)


def preserved_modern(row):
    data=verified(row['path'],row['sha256'])[row['start']:row['stop']]
    require(sha(data)==row['digest'],'Changed embedded symbol')
    obj=sx.parse(data.decode('utf8'))
    require(obj[0]=='symbol' and obj[1]==row['identifier'] and not sx.children(obj,'extends'),'Unresolved symbol inheritance')
    old=obj[1].split(':')[-1]
    obj[1]=sx.q(flat(row['requested']))
    for group in sx.children(obj,'symbol'):
        require(group[1].startswith(old+'_'),'Unit name mismatch '+group[1])
        group[1]=sx.q(obj[1]+group[1][len(old):])
    return obj


def make_cache(dest,rows):
    legacy={}
    modern=[]
    for r in rows:
        if r['start'] is not None:
            modern.append(preserved_modern(r))
        else:
            label,block=preserved_legacy(r)
            require(legacy.setdefault(label,block)==block,'Clashing definitions '+label)
    cache=dest/'working-cache.kicad_sym'
    require(len({flat(r['requested'])for r in rows})==len(rows),'Cache name collision')
    if legacy:
        lib=dest/('legacy-members.lib' if modern else 'working-cache.lib')
        lib.write_bytes(('EESchema-LIBRARY Version 2.4\n#encoding utf-8\n'+'\n'.join(legacy.values())+'\n#End Library\n').encode())
        execute('sym','upgrade','-o',cache,lib)
        doc=sx.parse(cache.read_text('utf8'))
    else:
        doc=['kicad_symbol_lib',['version',20241209],['generator',sx.q('oomp-recovery')]]
    if modern:
        doc.extend(modern)
        cache.write_text(sx.document(doc),encoding='utf8')
    names=[s[1] for s in sx.children(doc,'symbol')]
    require(len(names)==len(set(names)),'Duplicate cache entry')
    for r in rows:require(flat(r['requested']) in names,'Missing exported symbol '+r['requested'])
    return cache

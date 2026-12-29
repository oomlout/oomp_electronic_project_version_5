"""Relocate sibling libraries only when pinned CAD files can be verified in the same repository."""
from pathlib import PurePosixPath as P
from kicad_agents import kicad_sexpr as sx
import re
import shutil

PREFIX='$'+'{KIPRJMOD}/'
TYPES={'fp-lib-table':'.pretty','sym-lib-table':'.kicad_sym'}

def resolve(tree,folder,table,data):
    from boards.ingestion.proposals.working import relative
    suffix=TYPES[table]
    root=sx.parse(data.decode('utf-8-sig'))
    if root[0]!=table.replace('-','_'):raise ValueError('Wrong library table kind')
    stored={}
    remap={}
    for lib in sx.children(root,'lib'):
        types=sx.children(lib,'type')
        uris=sx.children(lib,'uri')
        if len(types)!=1 or types[0][1]!='KiCad' or len(uris)!=1:raise ValueError('Review library plugin')
        uri=uris[0][1]
        if not uri.startswith(PREFIX):raise ValueError('Library does not use project-relative paths')
        items=list(folder.parts)
        for segment in uri[len(PREFIX):].split('/'):
            if segment=='..':
                if not items:raise ValueError('Library is outside upstream repository')
                items.pop()
            else:
                relative(segment)
                items.append(segment)
        target=P(*items)
        if target.suffix!=suffix or not re.fullmatch(r'[\w. +\-]+',target.name):raise ValueError('Unsupported local library')
        names=[n for n in tree if (suffix=='.pretty' and P(n).parent==target and P(n).suffix=='.kicad_mod')
               or (suffix=='.kicad_sym' and P(n)==target)]
        if not names:raise ValueError('Library missing at pinned revision '+str(target))
        if target.parent==folder:continue
        for name in sorted(names):
            relative(name)
            stored[name]='shared/'+name
        mapped=PREFIX+target.name
        if mapped.lower() in (s.lower() for s in remap.values()) and uri not in remap:
            raise ValueError('Library basename collision')
        remap[str(uri)]=mapped
    return dict(paths=stored,remap=remap)


def relocate(folder,manifest):
    from boards.definitions.sources.working import checked,checksum
    if folder.name!='original_converted' or folder.parent.name!='publish':
        raise ValueError('Only relocate inside a new conversion')
    leaves={f['path']:f['sha256'] for f in manifest['files']}
    targets={}
    for table,spec in manifest['local_libraries'].items():
        if table not in TYPES:raise ValueError('Unexpected table')
        path=checked(folder,table)
        if checksum(path)!=leaves[table]:raise ValueError('Unverified table')
        root=sx.parse(path.read_text(encoding='utf-8-sig'))
        for name,stored in spec['paths'].items():
            src=checked(folder,stored)
            rel=P(name)
            output=str(P(rel.parent.name)/rel.name) if rel.suffix=='.kicad_mod' else rel.name
            if (stored!='shared/'+name or checksum(src)!=leaves[stored] or
                (rel.suffix!='.kicad_sym' and not(rel.suffix=='.kicad_mod' and rel.parent.suffix=='.pretty'))):
                raise ValueError('Unverified library member')
            dest=checked(folder,output)
            if dest.exists() or output.casefold() in targets:raise ValueError('Local library conflict '+output)
            targets[output.casefold()]=name
            dest.parent.mkdir(exist_ok=True,parents=True)
            shutil.copy2(src,dest)
        for lib in sx.children(root,'lib'):
            uri=sx.children(lib,'uri')[0]
            if uri[1] not in spec['remap']:continue
            new=spec['remap'][uri[1]]
            if not new.startswith(PREFIX) or not checked(folder,new[len(PREFIX):]).exists():
                raise ValueError('Missing library target')
            uri[1]=sx.q(new)
        path.write_text(sx.document(root),encoding='utf8')


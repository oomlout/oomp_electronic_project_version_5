"""Explicit evidence for second-pass local analysis. Never grant release permission."""
import re
from hashlib import sha256

# Bind to repository, type of document and positive statement. Conflicting
# licence signals are checked separately, including the exact file hashes.
RULES=[
 ('GNB-UAM/UAMSense','docs','For hardware: Attribution-ShareAlike 4.0 International <https://creativecommons.org/licenses/by-sa/4.0/>','CC-BY-SA-4.0','Hardware by Carlos Garcia-Saura. The GPL section addresses source code.',{'CC-BY-SA','GPL'}),
 ('dpapavas/lagrange-keyboard','docs','The controller PCB design residing in [kicad/](./kicad/), is distributed under the [GNU General Public License Version 3](./LICENSE.GPL).','GPL-3.0-PCB','KiCad controller board only. Retain the separate LICENSE.GPL text at the pinned revision. Software, models and documentation have other terms.',{'GPL'}),
 ('tops4u/Ram-Tester','notice','HARDWARE (schematics, PCB layout, Gerber files, KiCad project, BOM) -> CERN Open Hardware Licence v2 - Strongly Reciprocal (SPDX: CERN-OHL-S-2.0)','CERN-OHL-S-2.0','Hardware section by Andreas Hoffmann. Reconcile the missing linked licence text before distribution. Firmware has separate terms.',{'CERN-OHL','GPL','BSD'}),
 ('openbikesensor/OpenBikeSensor_PCB_Board','docs','Die eigenen Inhalte dieses Repositories sind lizensiert unter den Bedingungen der GNU Lesser General Public License.','LGPL-3.0','Repository-authored material only. Preserve the five modified KiCad footprint exceptions and their separate terms.',set()),
 ('Ralim/PiPlay','cad','License: CERN OHL V1.2','CERN-OHL-1.2','AudioHAT PCB title block only. Verify coverage of the accompanying sheet before distribution.',set()),
 ('asterics/FLipMouse','notice','The CC BY-SA 4.0 license applies to all hardware design files, documentation and all images.','CC-BY-SA-4.0','Hardware and documentation. GPL applies to software.',{'CC-BY-SA','GPL'}),
 ('free-pdk/easy-pdk-programmer-hardware','notice','CC-BY-SA-4.0 Attribution-ShareAlike 4.0 International','CC-BY-SA-4.0','Hardware repository and programming adapter sources.',{'CC-BY-SA'}),
 ('TT-392/RP2040-base','notice','Everything in this project is covered by the MIT license, except for the files in RP2040_base_libs/','MIT','Project files. Retain the separate KiCad library exception and CC BY-SA 4.0 terms.',{'MIT','CC-BY-SA'}),
 ('freetronics/POEREG','docs','The hardware portion of this project is licensed under the TAPR Open Hardware License','TAPR-OHL-1.0','Hardware only. Separate code terms. Check notification and modification conditions.',{'TAPR-OHL-1.0','BSD'}),
 ('FrameworkComputer/InputModules','docs','by Framework Computer Inc is licensed under CC BY 4.0','CC-BY-4.0','Input Modules. Confirm each sheet credit before distribution.',{'CC-BY'}),
 ('gloworm-vision/gloworm','cad','Licensed under CERN-OHL-P v2','CERN-OHL-P-2.0','CAD title block. Retain Franklin Harding credit.',{'CERN-OHL'}),
 ('number42net/sharp-pc1251','cad','License: Creative Commons Attribution 4.0','CC-BY-4.0','Board and schematic title blocks.',{'CC-BY'}),
 ('nup002/miniCO2','docs','The MiniCO2 hardware is licensed under CERN-OHL-S v2. This includes the PCB design files','CERN-OHL-S-2.0','Hardware, including PCB files. Firmware has separate terms.',{'CERN-OHL','GPL'}),
 ('profdc9/STM32surface','docs','licensed under the Creative Commons License CC-BY-SA 4.0. Software is copyrighted using the zlib','CC-BY-SA-4.0','Design credit Daniel Marks. Separate software terms.',{'CC-BY-SA'}),
 ('RonMcKay/capacitive-soil-moisture-sensor','docs','This project is licensed under the CERN-OHL-P v2','CERN-OHL-P-2.0','Project and CAD title block.',{'CERN-OHL'}),
 ('SukkoPera/Open2327RomAdapter','docs','Open Hardware licensed under the [CERN OHL v. 1.2]','CERN-OHL-1.2','Adapter hardware and both title blocks.',{'CERN-OHL'}),
 ('SukkoPera/OpenC64MegaDrivePadAdapter','docs','Open Hardware licensed under the [CERN OHL v. 1.2]','CERN-OHL-1.2','Adapter hardware and both title blocks.',{'CERN-OHL'}),
 ('Twisted-Fields/rp2040-motor-controller','notice','This work licensed under CERN-OHL-P','CERN-OHL-P-2.0','Preserve the project licence document.',{'CERN-OHL'}),
 ('Resaj/cyclops-project','docs','All these products are released under [Creative Commons Attribution-ShareAlike 4.0 International License]','CC-BY-SA-4.0','Project products. Check board attribution.',{'CC-BY-SA'}),
 ('Bemeier/bmek','docs','Jan Kolkmeier</a> is licensed under','CC-BY-4.0','BMEK Mechanical Keyboard by Jan Kolkmeier.',{'CC-BY'}),
]

def tapr_text(raw):
    from .scope_scan import extract
    found=[]
    lines=iter(extract(raw.decode('utf8','replace'),'cad'))
    for n,text in lines:
        if text=='Released under':
            pieces=[next(lines,None) for _ in range(3)]
            if pieces!=[[n+1,'the TAPR Open'],[n+2,'Hardware License:'],[n+3,'www.tapr.org/OHL']]:
                raise ValueError('Review split hardware notice')
            text+=' '+' '.join(piece[1] for piece in pieces)
        if re.fullmatch(r'(?:(?:copyright|\(c\))\s*20\d\d Freetronics(?: Pty Ltd| P/L)? (?:Designed by (?:Luke Weston|Adelmo Eloy) )?)?(?:Released|Licensed) under (?:the terms of )?(?:the )?TAPR Open Hardware License:? (?:http://)?(?:www\.)?tapr.org/ohl',text,re.I):
            found.append((n,text))
        elif re.search('licen|TAPR|Creative Commons|CC.BY|CERN|commercial|permission|reserved',text,re.I):
            raise ValueError('Review conflicting hardware notice')
    return found

def tapr_scope(folder,manifest,observed):
    candidates=[]
    for item in manifest['files']:
        name=item['path']
        if name not in ('working.sch','working.brd') and not name.startswith('upstream/'):continue
        raw=(folder/name).read_bytes()
        if sha256(raw).hexdigest()!=item['sha256']:raise ValueError('Changed hardware scope input')
        if name.startswith('working.'):
            for n,text in tapr_text(raw):candidates.append((0,item,n,text))
        elif 'readme' in name.lower():
            for n,text in enumerate(raw.decode('utf-8-sig','replace').splitlines(),1):
                if text.strip()=='Licensed under the TAPR Open Hardware License (www.tapr.org/OHL).':
                    candidates.append((1,item,n,text.strip()))
                elif re.search(r'CC.BY|CERN|Creative Commons|CC0|GPL|all rights reserved|MIT Licen',text,re.I):
                    return None
        elif (name.lower().endswith('-license_tapr.txt') and
                any(o['file']==name and o['signals']==['TAPR-OHL-1.0'] for o in observed)):
            candidates.append((2,item,1,'The TAPR Open Hardware License'))
    if not candidates:return None
    priority,item,n,text=min(candidates,key=lambda c:c[0])
    source=['Design text','Project README','Project hardware licence file'][priority]
    version=any(c[0]==2 for c in candidates)
    return dict(licence='TAPR-OHL-1.0' if version else 'TAPR-OHL',
                scope=source+'. Local review only. Confirm attribution, version, changes and notification terms before distribution.',
                source=item['path'],line=n,evidence=text,sha256=item['sha256'],url=item['source_url'],commit=manifest['upstream_commit'])

def hardware_statement(repo,folder,manifest,reported):
    """Check hardware-specific clauses. Preserve separate documentation and code terms."""
    def read_item(item):
        raw=(folder/item['path']).read_bytes()
        if sha256(raw).hexdigest()!=item['sha256']:raise ValueError('Hardware evidence changed')
        return raw.decode('utf-8-sig','replace')
    def record(item,text,hit,licence,scope):
        return dict(licence=licence,scope=scope,source=item['path'],line=text.count('\n',0,hit.start())+1,
                    evidence=' '.join(hit[0].split()),sha256=item['sha256'],url=item['source_url'],commit=manifest['upstream_commit'])
    if repo.startswith('Tinkerforge/') and not reported:
        from .scope_scan import extract
        docs={}
        for item in manifest['files']:
            name=item['path']
            if not name.endswith(('.kicad_sch','.kicad_pcb')):continue
            text=read_item(item)
            for _,line in extract(text,'cad'):
                if re.search(r'licen|CERN|CC.BY|commercial|GPL',line,re.I):
                    if not re.search(r'CERN OHL v[. ]+1\.1\b',line) or re.search(r'CC.BY|commercial|GPL|CERN OHL v[. ]+(?![. ]|1\.1\b)',line,re.I):
                        return None
            hit=re.search(r'(?m)^[ \t]*\(comment 1 "Licensed under CERN OHL v\.1\.1"\)',text)
            if hit:docs[name]=(item,text,hit)
        if {'working.kicad_sch','working.kicad_pcb'}<=docs.keys():
            return record(*docs['working.kicad_sch'],'CERN-OHL-1.1','Matching PCB and schematic title blocks. Preserve designer credits and all embedded notices.')
    if repo.startswith('OLIMEX/') and reported=={'GPL','CERN-OHL'}:
        found=[]
        for item in manifest['files']:
            if not item['path'].startswith('upstream/') or 'readme' not in item['path'].lower():continue
            text=read_item(item)
            hit=re.search(r'(?m)^\* Hardware is released under CERN Open Hardware Licence Version 2 -\s+Strongly Reciprocal[ \t\r]*\n\* Software is released under GPL3 Licensee[ \t\r]*$',text)
            if hit:found.append(record(item,text,hit,'CERN-OHL-S-2.0','Hardware. Separate GPL software terms. Retain silkscreen credits and check documentation terms.'))
            elif re.search(r'(?i)hardware (?:is|released)|CERN',text):return None
        if len(found)==1:return found[0]
    return None

def find(repo,folder,manifest,observed):
    if any(o['restricted'] for o in observed):return None
    reported={t for o in observed for t in o['signals']}
    clause=hardware_statement(repo,folder,manifest,reported)
    if clause:return clause
    if repo.startswith('freetronics/') and manifest.get('format')=='eagle' and reported<={'TAPR-OHL-1.0'}:
        return tapr_scope(folder,manifest,observed)
    if repo in ('watterott/senseBox-Sensors','watterott/senseBox-MCU') and not reported:
        from .scope_scan import extract
        phrase='Released under the CERN Open Hardware Lizenz 1.2 https://www.ohwr.org/projects/cernohl/wiki Designed by Watterott electronic for senseBox https://sensebox.de'
        cc='Released under the Creative Commons Attribution Share-Alike License. http://creativecommons.org/licenses/by-sa/4.0/ Designed by Stephan Watterott (Watterott electronic)'
        matches=[]
        for item in manifest['files']:
            if item['path'] not in ('working.sch','working.brd'):continue
            raw=(folder/item['path']).read_bytes()
            if sha256(raw).hexdigest()!=item['sha256']:raise ValueError('Scope drift')
            for n,text in extract(raw.decode('utf8','replace'),'cad'):
                if item['path']=='working.sch' and text in (phrase,cc):matches.append((item,n,text))
                elif re.search(r'licen|lizenz|released|CC.BY|TAPR|CERN',text,re.I):return None
        if matches and len({x[2] for x in matches})==1:
            item,n,phrase=matches[0]
            scope=('Designed by Stephan Watterott (Watterott electronic).' if phrase==cc
                   else 'Designed by Watterott electronic for senseBox. Preserve all schematic credits.')
            return dict(licence='CC-BY-SA-4.0' if phrase==cc else 'CERN-OHL-1.2',scope=scope,
                        source=item['path'],line=n,evidence=phrase,sha256=item['sha256'],url=item['source_url'],commit=manifest['upstream_commit'])
    for owner,kind,phrase,tag,scope,allowed in RULES:
        if repo!=owner or not reported<=allowed:continue
        for item in manifest['files']:
            name=item['path']
            if name.startswith('upstream/'):source='docs' if 'readme' in name.lower() else 'notice'
            elif name in ('working.kicad_sch','working.kicad_pcb'):source='cad'
            else:continue
            if source!=kind:continue
            raw=(folder/name).read_bytes()
            if sha256(raw).hexdigest()!=item['sha256']:raise ValueError('Changed scope file')
            text=raw.decode('utf8','replace')
            match=re.search(r'\s+'.join(map(re.escape,phrase.split())),text)
            if not match:continue
            if owner=='dpapavas/lagrange-keyboard' and manifest['upstream_design']!='kicad/keyboard_mcu':continue
            if owner=='Ralim/PiPlay' and manifest['upstream_design']!='Electronics/AudioHAT/AudioHAT':continue
            if owner=='openbikesensor/OpenBikeSensor_PCB_Board':
                if (manifest['upstream_design']!='OpenBikeSensorLite/OpenBikeSensorLite'
                        or 'Nicht unter diese Lizenz fallen:' not in text
                        or 'CC-BY-SA 4.0 mit Modifikationen' not in text
                        or not any(o['heading'].strip()=='GNU LESSER GENERAL PUBLIC LICENSE' for o in observed)):continue
            if owner=='Bemeier/bmek' and 'creativecommons.org/licenses/by/4.0/' not in text:continue
            if owner.startswith('Twisted-Fields/') and 'Version 2' not in text:continue
            if kind=='cad' and '(comment ' not in text[text.rfind('\n',0,match.start())+1:match.start()]:continue
            return dict(licence=tag,scope=scope,source=name,line=text.count('\n',0,match.start())+1,
                        evidence=phrase,sha256=item['sha256'],url=item['source_url'],commit=manifest['upstream_commit'])
    return None


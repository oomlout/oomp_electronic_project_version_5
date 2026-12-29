"""Audited normalization of two legacy identities. Scope by exact design bytes."""
from pathlib import Path
import hashlib,json,uuid
from kicad_agents import kicad_sexpr as sx

BOARDS={
 'oomp_project_github_angelnu_lorawan_sensor_generic_sensor_current':('switches',
    '293ab403f340e2271bb7c162a5fba38a76c4c8a07affb79272225d3faf17a6c0',
    '24894bedfcbe1df8a25446aadbd72a1c38eef7abd77bc7ece7263bc18a6201b4',
    '2e4a25d04dd790906f25207104c36a06070c3a0afd01fa96413ef3730694f273'),
 'oomp_project_github_gloworm_vision_gloworm_ledboard_current':('fiducials',
    '8ec7561b6f89b6210e81f2afd8657dae63d4b0081f0fdbbd91f58b9906c1104a',
    'e715ca9478bfb4c690146b56071630a118469a9ec972528ff6e3b2a6a4c14a8d',
    'b9c46caba5d7e54c379fecca6630465df4cdbf862e6dc286acb1eb401a33a499')}

def applies(board,records):
    if board not in BOARDS:return None
    kind,*digests=BOARDS[board]
    if [records.get(n) for n in ('working.kicad_pcb','working.sch','working-cache.lib')]!=digests:
        raise ValueError('Review changed legacy identity evidence')
    return kind

def switches(sheet,source):
    changes=[]
    for label,stamp in [('BOOT','5ECB9728'),('RESET','5ECB7E79')]:
        ref=label+'1'
        token='(path /'+stamp+')'
        header=f'L Switch:SW_Push {ref}\nU 1 1 {stamp}\n'
        field=f'F 0 "{ref}"'
        if (source.count(token)!=1 or sheet.count(header)!=1 or sheet.count(field)!=1
            or f'F 0 "{label}"' in sheet or source.count(f'(fp_text reference {label} ')!=1):
            raise ValueError('Legacy switch identity drift')
        footprint='Button_Switch_SMD:SW_SPST_TL3342'
        module=source.split(token)[1].split('\n  )')[0]
        symbol=sheet.split(header)[1].split('$EndComp')[0]
        if (f'(fp_text reference {label} ' not in module or f'(fp_text value {label} ' not in module
            or field not in symbol or f'F 1 "{label}"' not in symbol or f'F 2 "{footprint}"' not in symbol
            or not source.split(token)[0].rsplit('(module ',1)[-1].startswith(footprint+' ')):
            raise ValueError('Switch path, value or footprint mismatch')
        sheet=sheet.replace(header,header.replace(ref,label)).replace(field,f'F 0 "{label}"')
        changes.append(dict(path=stamp,schematic=ref,pcb=label,normalized=label))
    return sheet,changes

def fiducials(raw):
    old='00000000-0000-0000-0000-00005f0973c8'
    new=str(uuid.uuid5(uuid.NAMESPACE_URL,'oomp:gloworm:ledboard:'+old+':FID3'))
    board=sx.parse(raw)
    items=[fp for fp in sx.children(board,'footprint') if sx.value(fp,'uuid')==old]
    if len(items)!=2 or raw.count(old)!=2 or new in raw:raise ValueError('Check duplicate fiducial identity')
    refs={}
    for item in items:
        pads=sx.children(item,'pad')
        names=[p[2] for p in sx.children(item,'property') if p[1]=='Reference']
        if (len(names)!=1 or item[1]!='Fiducial:Fiducial_1mm_Mask2mm' or sx.child(item,'path')
            or len(pads)!=1 or pads[0][1:4]!=['','smd','circle'] or sx.child(pads[0],'net')
            or sx.child(pads[0],'layers')!=['layers','F.Cu','F.Mask']):
            raise ValueError('Not an isolated fiducial')
        refs[names[0]]=sx.child(item,'at')[1:]
        if names[0]=='FID3':sx.child(item,'uuid')[1]=sx.q(new)
    if refs!={'FID2':['40.25','65.25'],'FID3':['99.75','65.25']}:raise ValueError('Changed fiducial placement')
    # Compare the complete parsed document. Emit a single UUID replacement only.
    for i in (raw.find(old),raw.rfind(old)):
        patched=raw[:i]+new+raw[i+len(old):]
        if sx.parse(patched)==board:return patched,dict(ref='FID3',original=old,converted=new)
    raise ValueError('Changed unrelated PCB fields')

def convert(folder,original,kind,translate,cli):
    if folder.name!='original_converted' or folder.parent.name!='publish':
        raise ValueError('Require temporary translation directory')
    source=original/'working.kicad_pcb'
    sheet=folder/'working.sch'
    prior=sheet.read_bytes()
    if kind=='switches':
        text,changes=switches(sheet.read_text('utf8'),source.read_text('utf8'))
        try:
            sheet.write_text(text,encoding='utf8',newline='\n')
            result=translate(folder,cli,source)
        finally:sheet.write_bytes(prior)
        if result['membership_sha256']!='c68ef317a8f34ae6d9246b44c2b061b4a38dc0f9f4667959ad5b13ef0a01b54e':
            raise ValueError('Switch net membership changed')
        result['reference_aliases']=changes
        (folder/'legacy_sheet.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
        return result
    if kind!='fiducials':raise ValueError('Unreviewed legacy identity')
    pcb=folder/'working.kicad_pcb'
    report=folder/'legacy_upgrade.json'
    data=json.loads(report.read_bytes())
    if hashlib.sha256(pcb.read_bytes()).hexdigest()!=data['pcb_sha256']:raise ValueError('Board drift')
    patched,change=fiducials(pcb.read_bytes().decode('utf8'))
    pcb.write_bytes(patched.encode('utf8'))
    data.update(fiducial_identity=change,pcb_sha256=hashlib.sha256(pcb.read_bytes()).hexdigest())
    report.write_text(json.dumps(data,indent=2)+'\n',encoding='utf8')
    return translate(folder,cli,source)


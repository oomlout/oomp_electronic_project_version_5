"""Exercise expansion fences without touching working boards or the Git remote."""
import tempfile,unittest
from pathlib import Path
from boards.build.expansion.working import reconcile
from boards.ingestion.proposals.working import source_map
from boards.ingestion.legacy_schematic.working import validate_netlist

class Regression(unittest.TestCase):
    def test_public_cad_does_not_infer_licence(self):
        from boards.ingestion.expansion.public_hardware import provenance,decision,SCOPE_HOLDS
        rev='1'*40
        v=dict(repository='org/board',revision_sha=rev,path='hardware/test board.brd')
        def member(s):
            return dict(path='working'+s,sha256='2'*64,source_url='https://raw.githubusercontent.com/org/board/'+rev+'/hardware/test%20board'+s)
        m=dict(format='eagle',upstream_commit=rev,upstream_design='hardware/test board',files=[member('.brd'),member('.sch')])
        self.assertFalse(provenance(v,m,[])['licence_inferred'])
        for reason in SCOPE_HOLDS:
            self.assertFalse(decision('hold',reason,{}))
            self.assertTrue(decision('hold',reason,{'duplicate':['project']}))
        self.assertEqual(decision('hold','missing schematic',{}),'missing schematic')
        m['files'].append(dict(path='upstream/1-LICENSE',sha256='f'*64))
        notice=dict(file='upstream/1-LICENSE',restricted=True,sha256='f'*64)
        self.assertEqual(provenance(v,m,[notice])['restriction_flags'],[notice['file']])
        with self.assertRaises(ValueError):provenance(v,m,[])
        m['files'][0]['source_url']=m['files'][0]['source_url'].replace(rev,'main')
        with self.assertRaises(ValueError):provenance(v,m,[notice])

    def test_technical_receipts_require_current_pin(self):
        from boards.ingestion.expansion.technical_retry import eligible
        row=dict(key='k',repository='x/y',revision_sha='a'*40)
        blob='e69de29bb2d1d6434b8b29ae775ad8c2e48c5391'
        item=dict(path='README.md',received=blob,blob=blob,size=0,sha256='a'*64)
        scan=dict(key='k',repo='x/y',rev='a'*40,reason='empty file',files=[item])
        self.assertTrue(eligible(row,scan,{}))
        self.assertFalse(eligible(row,dict(scan,rev='b'*40),{}))
        item['path']='board.kicad_pcb'
        self.assertFalse(eligible(row,scan,{}))

    def test_unmarked_legacy_pad_requires_both_layouts(self):
        from boards.functional_blocks.catalogue.intake.working import floating_legacy_contact
        pin=dict(pin='3',net='unconnected-(J1-SDA-Pad3)',electrical_type='passive')
        n='Net-(J1-Pad3)'
        pad=dict(kind='pad',reference='J1',number='3')
        def trial(count=1,pads=None,raw=('J1','3'),new=('J1','3')):
            return floating_legacy_contact(pin,'J1',[n],{n:pads or [pad]},{pin['net']:count},{n:raw},{n:new})
        self.assertIn('No design intent',trial()['evidence'])
        self.assertIsNone(trial(raw=None))
        self.assertIsNone(trial(new=('J1','4')))
        self.assertIsNone(trial(pads=[pad,dict(kind='via')]))
        self.assertIsNone(trial(count=2))
        pin['net']='SDA'
        self.assertIsNone(trial())

    def test_shield_requires_one_closed_group(self):
        from boards.ingestion.expansion.shield_tabs import tab_graph
        p=dict(kind='pad',reference='USB',number='6',layers=['F.Cu'],position=[0,0])
        s=dict(kind='segment',start=[0,0],end=[0,2],layers=['F.Cu'])
        pair=[p,dict(p,position=[0,2]),s]
        self.assertTrue(tab_graph(pair,'USB','6'))
        self.assertTrue(tab_graph(pair+[dict(p,position=[0,1])],'USB','6'))
        for extra in (dict(p,reference='J1'),dict(kind='via'),dict(s,end=[1,2]),dict(p,position=[1,1])):
            self.assertFalse(tab_graph(pair+[extra],'USB','6'))

    def test_false_mechanical_evidence_stops(self):
        from boards.ingestion.expansion.legacy_sites import reconcile
        with self.assertRaises(ValueError):
            reconcile('1774f1',dict(files=[]),None,None,[],{},None,None)

    def test_dense_layout_budget(self):
        from boards.ingestion.proposals.working import size_limit,LIMIT
        for n in ('demo.kicad_pcb','demo.kicad_sch'):
            self.assertEqual(size_limit(n),3*LIMIT)
        for n in ('README.md','example.fbx','demo.kicad_pcb.lib','project.kicad_pro'):
            self.assertEqual(size_limit(n),LIMIT)

    def test_primary_rename_during_staging(self):
        import json,hashlib,tempfile
        from pathlib import Path
        from boards.ingestion.proposals.working import stage
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            pro=json.dumps(dict(schematic=dict(top_level_sheets=[
                dict(filename='sensor.kicad_sch'),dict(filename='io.kicad_sch')]))).encode()
            for path,data in [('sensor.kicad_pro',pro),('sensor.kicad_pcb',b'(kicad_pcb)'),
                              ('sensor.kicad_sch',b'(kicad_sch)'),('io.kicad_sch',b'(kicad_sch)')]:
                (root/path).write_bytes(data)
            packet=dict(project='sensor',repository='test/primary',revision_sha='a'*40,
                        pcb_path='sensor.kicad_pcb',project_path='sensor.kicad_pro',schematic_path='sensor.kicad_sch',
                        pcb_sha256=hashlib.sha256(b'(kicad_pcb)').hexdigest(),notices=[],extra_sheets=['io.kicad_sch'],
                        schematic_sha256=hashlib.sha256(b'(kicad_sch)').hexdigest())
            action,key=stage(packet,root,root/'staged',live=root/'live')
            self.assertEqual(action,'staged')
            self.assertEqual((root/'staged/config/part_details'/key/'original/working.kicad_pro').read_bytes(),pro)
            (root/'sensor.kicad_pro').write_bytes(pro.replace(b'sensor.',b'wrong.'))
            with self.assertRaisesRegex(ValueError,'Unverified primary'):
                stage(packet,root,root/'bad',live=root/'live')

    def test_power_split_needs_exact_pads_and_only_supply_symbols(self):
        from boards.ingestion.expansion.eagle_supply import corrected,patch
        groups={'5V':[('A','1')],'+5V':[('B','1')],'REG_5V':[('U','3')]}
        self.assertEqual(corrected(groups,'5V',[('A','1'),('B','1')])['REG_5V'],[('U','3')])
        with self.assertRaises(ValueError):corrected(groups,'5V',[('A','1')])
        sheet='(kicad_sch (symbol (property "Reference" "#PWR01") (property "Value" "5V")))'
        self.assertIn('"+5V"',patch(sheet,'+5V',1))
        with self.assertRaises(ValueError):patch(sheet.replace('#PWR01','C12'),'+5V',1)

    def test_embedded_only(self):
        from boards.ingestion.expansion.embedded import inspect
        pcb=b'(kicad_pcb (footprint "D" (pad 1)))'
        sheet=b'(kicad_sch (lib_symbols (symbol "R" (symbol "R_1_1"))) (symbol (lib_id "R")))'
        tables={'fp-lib-table':b'(fp_lib_table (lib (uri "D:/test.pretty")))'}
        self.assertEqual(inspect(pcb,[sheet],tables)['symbols'],1)
        with self.assertRaises(ValueError):inspect(pcb,[sheet,sheet.replace(b'lib_id "R"',b'lib_id "C"')],tables)
        with self.assertRaises(ValueError):inspect(pcb.replace(b'(pad 1)',b''),[sheet],tables)
        with self.assertRaises(ValueError):inspect(pcb,[sheet],{'fp-lib-table':b'(sym_lib_table)'})

    def test_empty_auxiliary_is_not_empty_cad(self):
        from boards.ingestion.proposals.working import auxiliary_placeholder
        self.assertTrue(auxiliary_placeholder('a/README.rst'))
        self.assertTrue(auxiliary_placeholder('a/f.kicad_dru'))
        for name in ('a/README.sch','a/f.kicad_sch','a/f.kicad_pcb','a/README.md/foo.lib'):
            self.assertFalse(auxiliary_placeholder(name))

    def test_legacy_warnings_preserve_actual_failures(self):
        from boards.ingestion.expansion.art import legacy_messages,legacy_note
        lines=['12:11:30: Warning: Legacy zone fill strategy is not supported anymore.',
               'Zone fills will be converted on best-effort basis.']
        self.assertTrue(legacy_messages(lines))
        self.assertFalse(legacy_messages(lines+['Warning: Invalid zero-sized pad pinned to 1µm in']))
        doc=dict(issues=['missing pad U1.1'],review_required='')
        legacy_note(doc,'Old zone fill',True)
        self.assertEqual(doc['issues'],['missing pad U1.1'])
        self.assertEqual(doc['conversion_warnings'],['Old zone fill'])
        legacy_note(doc,'Unrecognized conversion',False)
        self.assertEqual(doc['issues'][-1],'Unrecognized conversion')

    def test_legacy_identities_are_scoped(self):
        from boards.ingestion.expansion.legacy_identity import BOARDS,applies,switches
        self.assertIsNone(applies('different',{}))
        for board,(kind,pcb,sch,cache) in BOARDS.items():
            inputs={'working.kicad_pcb':pcb,'working.sch':sch,'working-cache.lib':cache}
            self.assertEqual(applies(board,inputs),kind)
            for name in inputs:
                with self.assertRaises(ValueError):applies(board,{**inputs,name:'0'*64})
        with self.assertRaises(ValueError):switches('','')

    def test_fiducial_cannot_change_copper(self):
        from boards.ingestion.expansion.legacy_identity import fiducials
        uid='00000000-0000-0000-0000-00005f0973c8'
        def mark(ref,x):
            return f'(footprint "Fiducial:Fiducial_1mm_Mask2mm" (uuid "{uid}") (at {x} 65.25) (property "Reference" "{ref}") (pad "" smd circle (layers "F.Cu" "F.Mask")))'
        raw='(kicad_pcb '+mark('FID2','40.25')+mark('FID3','99.75')+')'
        patched,change=fiducials(raw)
        self.assertEqual(patched.replace(change['converted'],uid),raw)
        for token,replacement in [('(layers','(net 2) (layers'),('pad ""','pad "1"'),('FID3','FID2'),('40.25','99.75')]:
            with self.assertRaises(ValueError):fiducials(raw.replace(token,replacement))

    def test_separate_hardware_notice(self):
        from boards.ingestion.expansion.scope_bank import find
        from hashlib import sha256
        text='* Hardware is released under CERN Open Hardware Licence Version 2 -\n  Strongly Reciprocal\n* Software is released under GPL3 Licensee\n'
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'upstream/2-README.md'
            path.parent.mkdir()
            path.write_bytes(text.encode())
            entry=dict(path='upstream/2-README.md',source_url='example',sha256=sha256(text.encode()).hexdigest())
            m=dict(files=[entry],upstream_commit='1'*40)
            def check(repo,tags,restricted=False):
                return find(repo,Path(tmp),m,[dict(signals=tags,restricted=restricted)])
            tags=['GPL','CERN-OHL']
            self.assertEqual(check('OLIMEX/example',tags)['licence'],'CERN-OHL-S-2.0')
            self.assertIsNone(check('Other/example',tags))
            self.assertIsNone(check('OLIMEX/example',tags+['MIT']))
            self.assertIsNone(check('OLIMEX/example',tags,True))
            path.write_bytes(text.replace('Strongly','Weakly').encode())
            with self.assertRaises(ValueError):check('OLIMEX/example',tags)

    def test_historical_cache_pin_cannot_replace_project(self):
        row=dict(repository='owner/design',revision_sha='a'*40,pcb_path='dev.kicad_pcb',
                 schematic_path='dev.sch',project_path='dev.pro',legacy_sheet=True)
        paths={name:'1'*64 for name in ('dev.kicad_pcb','dev.sch','dev.pro')}
        item=dict(path='dev-cache.lib',sha256='2'*64,unchanged=paths,commit='b'*40)
        row.update(historical_cache=item,source_files=[dict(path=p,sha256=h) for p,h in paths.items()]+
                   [dict(path='dev-cache.lib',sha256='2'*64)])
        result=source_map(row)
        for name,(_,url) in result.items():
            self.assertIn('/'+('b' if name=='dev-cache.lib' else 'a')*40+'/',url)
        for update in (dict(path='dev.pro'),dict(unchanged={}),dict(sha256='3'*64),
                       dict(commit='main'),dict(commit='a'*40)):
            with self.assertRaises(ValueError):source_map(dict(row,historical_cache=dict(item,**update)))

    def test_plain_notice_boundaries(self):
        from boards.ingestion.expansion.scope_bank import tapr_text
        def xml(s):
            return ('<eagle><plain>'+''.join('<text>'+x+'</text>\n' for x in s)+'</plain></eagle>').encode()
        rows=['Released under','the TAPR Open','Hardware License:','www.tapr.org/OHL']
        self.assertEqual(tapr_text(xml(rows)),[(1,' '.join(rows))])
        with self.assertRaises(ValueError):tapr_text(xml(rows+['CC-BY-SA']))
        with self.assertRaises(ValueError):tapr_text(xml(rows[:2]))
        self.assertEqual(tapr_text(b'<eagle><library><text>Released under the TAPR Open Hardware License tapr.org/ohl</text></library></eagle>'),[])

    def test_supplemental_titles(self):
        row=dict(repository='owner/design',revision_sha='a'*40,pcb_path='main.brd',schematic_path='main.sch')
        for name in ('_rewrite_README.md','README.markdown'):
            self.assertEqual(source_map(dict(row,notices=[name]))[name][0],'upstream/1-'+name)
        for name in ('../../README.md','README.exe','Readme.md.txt','arbitrary_README.md'):
            with self.assertRaises(ValueError):source_map(dict(row,notices=[name]))

    def test_cli_selection_restored_after_failed_export(self):
        import os
        from unittest.mock import patch
        from boards.ingestion.expansion.live_validation import validation_cli
        with patch.dict(os.environ,dict(KICAD_CLI='previous',KICAD_IMPORT_CLI='importer',KICAD_STABLE_CLI='stable')):
            with self.assertRaises(RuntimeError),validation_cli({'format':'eagle'}):
                self.assertEqual(os.environ['KICAD_CLI'],'importer')
                raise RuntimeError('bad export')
            self.assertEqual(os.environ['KICAD_CLI'],'previous')
            os.environ.pop('KICAD_CLI')
            with validation_cli({'format':'kicad'}):
                self.assertEqual(os.environ['KICAD_CLI'],'stable')
            self.assertNotIn('KICAD_CLI',os.environ)

    def test_legacy_isolated_pad(self):
        from boards.functional_blocks.catalogue.intake.working import isolated_contact,unrouted_legacy_nets
        pin=dict(pin='4',net='unconnected-(J1-ID-Pad4)',electrical_type='passive+no_connect')
        net='Net-(J1-Pad4)'
        pad=dict(kind='pad',reference='J1',number='4')
        self.assertTrue(isolated_contact(pin,'J1',[net],{net:[pad]}))
        self.assertFalse(isolated_contact(dict(pin,electrical_type='passive'),'J1',[net],{net:[pad]}))
        self.assertFalse(isolated_contact(pin,'J1',['VBUS'],{'VBUS':[pad]}))
        self.assertFalse(isolated_contact(pin,'J1',[net],{net:[pad,pad]}))
        with tempfile.TemporaryDirectory() as folder:
            f=Path(folder)/'board.kicad_pcb'
            fp='(footprint "USB" (property "Reference" "J1") (pad "4" smd rect (net 3 "Net-(J1-Pad4)")))'
            for extra in ['',fp,'(zone (net 3))','(arc (net 3))','(segment (net 3))','(via (net 3))']:
                f.write_text('(kicad_pcb (net 3 "Net-(J1-Pad4)") '+fp+extra+')')
                self.assertEqual(unrouted_legacy_nets(f),{} if extra else {net:('J1','4')})

    def test_eagle_diagram_name(self):
        from boards.functional_blocks.catalogue.partition.working import diagram_edges
        def resolve(net,name,contacts):
            parts={r:dict(pins=[dict(net=name,pcb_nets=[net],pin='1',unit='A')]) for r in ('J1','R1')}
            return diagram_edges([[0,1,'signal',net]],parts,{net:dict(terminals=contacts)})[1]
        both=['J1.1','R1.1']
        self.assertEqual(resolve('N$4','Net-(J1-Pad1)',both),{'N$4':'Net-(J1-Pad1)'})
        self.assertEqual(resolve('N$4','Net-(J1-Pad1)',both+['J2.2']),{})
        self.assertEqual(resolve('/{slash}CTS','//CTS',both),{'/{slash}CTS':'//CTS'})
        self.assertEqual(resolve('/{slash}CTS','//RTS',both),{})
        self.assertEqual(resolve('D+','D-',both),{})

    def test_reconcile(self):
        old=dict(wave='B',project_id='old',short='123456',manual='keep')
        addition=dict(wave='Next',project_id='new',short='abcdef')
        pair={'new':(addition,[dict(project='new',board='abcdef')])}
        first=reconcile([old],pair,{'new','old'})
        self.assertEqual(first,[old,addition])
        self.assertEqual(reconcile(first,pair,{'new','old'}),first)
        for rows,entries,live in [
            ([old],{}, {'old','new'}),([old],pair,{'new'}),([old,old],pair,{'old','new'}),
            (first,{'new':(dict(addition,short='543210'),[])},{'new','old'}),
            ([old],{'new':(dict(addition,short=old['short']),[])},{'new','old'}),
            ([old],{'new':(dict(addition,project_id='swap'),[])},{'new','old'}),
            ([old],{'new':(addition,[dict(project='old',board=old['short'])])},{'new','old'})]:
            with self.assertRaises(ValueError):reconcile(rows,entries,live)

    def test_legacy_cannot_be_mistaken_for_eagle(self):
        row=dict(repository='vendor/design',revision_sha='a'*40,pcb_path='pcb/main.kicad_pcb',
                 schematic_path='pcb/main.sch',project_path='pcb/main.pro')
        with self.assertRaises(ValueError):source_map(row)
        result=source_map(dict(row,legacy_sheet=True))
        self.assertEqual(result['pcb/main-cache.lib'][0],'working-cache.lib')
        for invalid in (dict(extra_sheets=['main2.kicad_sch']),dict(schematic_path='main.sch'),dict(project_path=None)):
            with self.assertRaises(ValueError):source_map(dict(row,legacy_sheet=True,**invalid))

    def test_empty_and_crossed_legacy_exports(self):
        with tempfile.TemporaryDirectory() as work:
            listing=Path(work)/'export.xml'
            layout=Path(work)/'layout.kicad_pcb'
            layout.write_text('(kicad_pcb (footprint "R" (property "Reference" "R1") (pad "1" smd rect (net 1 "A"))) (footprint "C" (property "Reference" "C1") (pad "1" smd rect (net 1 "A"))))')
            xml='<export><components><comp ref="R1"/><comp ref="C1"/></components><nets><net><node ref="R1" pin="1"/><node ref="C1" pin="1"/></net></nets></export>'
            refs={'R1','C1'}
            listing.write_text(xml)
            self.assertEqual(validate_netlist(listing,refs,layout)['connected_pins'],2)
            for bad in ('<export/>',xml.replace('C1" pin="1"','C1" pin="2"'),xml.replace('<node ref="C1" pin="1"/>','')):
                listing.write_text(bad)
                with self.assertRaises(ValueError):validate_netlist(listing,refs,layout)


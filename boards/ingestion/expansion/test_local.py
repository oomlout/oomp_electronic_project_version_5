"""Reproducible checks for upstream-local KiCad dependencies and custom layer names."""
from pathlib import Path, PurePosixPath
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
from types import SimpleNamespace
import hashlib

from boards.ingestion.local_libraries.working import PREFIX,resolve,relocate

class PublicHardwareCredit(TestCase):
    def test_poextract_retains_both_notices_only_for_reviewed_bytes(self):
        from .notice_review import reviewed_notice, _POE_NOTICE, _POE_FILES
        key = '69d912879f20'
        source = dict(upstream_repository='https://github.com/freetronics/POEXTRACT.git',
                      upstream_commit='c809a131ff7a8efd3ea67076c96bf05c002ca65d',
                      files=[dict(path=p, sha256=h) for p,h in _POE_FILES.items()])
        page = '\n'.join([_POE_NOTICE, *_POE_FILES])
        self.assertTrue(reviewed_notice(key, source, _POE_NOTICE, page))
        self.assertFalse(reviewed_notice('other', source, _POE_NOTICE, page))
        self.assertFalse(reviewed_notice(key, source, '', page))
        self.assertFalse(reviewed_notice(key, dict(source, upstream_commit='other'), _POE_NOTICE, page))
        self.assertFalse(reviewed_notice(key, source, _POE_NOTICE, page.replace(_POE_NOTICE, '')))
        self.assertFalse(reviewed_notice(key, source, _POE_NOTICE, page.replace('3-Contrib.txt', '')))
        self.assertFalse(reviewed_notice(key, source, 'Review required.', page))
        source['files'][0]['sha256'] = '0'*64
        self.assertFalse(reviewed_notice(key, source, _POE_NOTICE, page))
        self.assertFalse(reviewed_notice(key, source, 'Other design credit', page))


class EagleClockCases(TestCase):
    def test_clock_requires_exact_design_and_revision(self):
        from . import eagle_labels as el
        self.assertTrue(el.applies(el.PROJECT,el.FILES))
        self.assertFalse(el.applies('other',el.FILES))
        self.assertFalse(el.applies(el.PROJECT,dict(el.FILES,**{'working.sch':'other'})))

    def test_clock_requires_exact_net_delta(self):
        from . import eagle_labels as el
        before = {el.OPEN:[el.PIN], el.CLOCK:el.OTHERS, 'A0':[('H1','1')]}
        after = el.corrected(before)
        self.assertEqual(after, {el.CLOCK:sorted(el.OTHERS+[el.PIN]), 'A0':[('H1','1')]})
        self.assertEqual(el.corrected(after),after)
        for field in [el.OPEN,el.CLOCK]:
            with self.assertRaises(ValueError):
                el.corrected({**before,field:before[field]+[('J5','2')]})

class LibraryCases(TestCase):
    def run_isolated(self):
        """Run intake checks in the guarded workspace, even from a live checkout."""
        from project_config import ROOT
        if ROOT.name=='next_catalogue' and ROOT.parent.name=='data_not_in_git':
            return False
        import importlib,sys,subprocess
        with self.assertRaisesRegex(RuntimeError,'isolated next_catalogue'):
            importlib.import_module('boards.ingestion.expansion.acquire')
        stage=ROOT/'data_not_in_git/next_catalogue'
        mirror=stage/'boards/ingestion/expansion/test_local.py'
        if not mirror.is_file():
            self.skipTest('No isolated ingestion workspace')
        self.assertEqual(mirror.read_bytes(),Path(__file__).read_bytes())
        subprocess.run([sys.executable,'-B','-m','unittest',self.id()],cwd=stage,check=True,
                       capture_output=True,timeout=60)
        return True

    def test_owner_case_requires_matching_pin_blob_and_exact_path(self):
        if self.run_isolated():return
        from . import acquire
        rev='1'*40
        blob='2'*40
        row=dict(repository='vendor/Device',revision_sha=rev,path='Board.brd',blob=blob)
        with TemporaryDirectory() as name, patch.object(acquire,'D',Path(name)):
            dest=Path(name)/'trees'/row['repository']/(rev+'.json')
            saved=dict(commit=rev,repo='Vendor/Device',files={'Board.brd':[blob,30]})
            acquire.put(dest,saved)
            self.assertEqual(acquire.tree(row),saved['files'])
            for change in ({'blob':'3'*40},{'blob':''},{'path':'board.brd'}):
                with self.assertRaisesRegex(ValueError,'identity conflict'):
                    acquire.tree(dict(row,**change))
            for change in ({'commit':'4'*40},{'repo':'other/Device'}):
                acquire.put(dest,dict(saved,**change))
                with self.assertRaisesRegex(ValueError,'identity conflict'):
                    acquire.tree(row)

    def test_conflicting_design_notice(self):
        from .checks import reviewed_credit
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            p=root/'upstream/README.md'
            p.parent.mkdir()
            p.write_bytes(b'Licensed under the TAPR Open Hardware License. Creative Commons Attribution-ShareAlike 3.0 License')
            manifest=dict(upstream_repository='https://github.com/freetronics/POEXTRACT.git',
                files=[dict(path='upstream/README.md',sha256=hashlib.sha256(p.read_bytes()).hexdigest())])
            self.assertTrue(reviewed_credit(manifest,root).startswith('Review required.'))
            p.write_bytes(b'edited')
            with self.assertRaisesRegex(ValueError,'Changed attribution'):
                reviewed_credit(manifest,root)

    def test_shared_notices_keep_scope_and_order(self):
        if self.run_isolated():return
        from .acquire import notice_files
        rows=['z/README.md','b/README.md','b/d/COPYING','LICENCE-HARDWARE.md','LICENSE',
              'b/d/working.sch','license/Contrib.txt','license/Changes.txt','b/d/sub/NOTICE']
        self.assertEqual(notice_files(rows,PurePosixPath('b/d')),[
            'b/README.md','b/d/COPYING','LICENSE','LICENCE-HARDWARE.md','license/Changes.txt','license/Contrib.txt'])

    def test_repeated_blob_requires_same_url_pin_and_budget(self):
        if self.run_isolated():return
        from . import acquire
        data=b'board'
        blob=hashlib.sha1(b'blob 5\0'+data).hexdigest()
        with patch.object(acquire,'_BLOBS',{}),patch.object(acquire,'request',return_value=data) as get:
            for size in (None,5):
                self.assertEqual(acquire.pinned_bytes('A',blob,size,5),data)
            self.assertEqual(get.call_count,1)
            with self.assertRaises(ValueError):acquire.pinned_bytes('A',blob,None,4)
            with self.assertRaises(ValueError):acquire.pinned_bytes('A',blob,3,5)
            with self.assertRaises(ValueError):acquire.pinned_bytes('A','0'*40,None,5)
            self.assertEqual(acquire.pinned_bytes('B',blob,5,5),data)
            self.assertEqual(get.call_count,3)
            acquire._BLOBS['A',blob]=b'wrong'
            with self.assertRaises(ValueError):acquire.pinned_bytes('A',blob,5,5)

    def test_recovery_reviews_all_impacted_groups(self):
        if self.run_isolated():return
        import json
        from . import cycle
        rows=[dict(key=str(i),batch=i//2+1,path='board.kicad_pcb',revision_sha='a'*40,
                   decision='local analysis' if i%2==0 else 'hold') for i in range(6)]
        with TemporaryDirectory() as tmp:
            d=Path(tmp)
            led=d/'ledger.json'
            led.write_text(json.dumps({r['key']:dict(status='hold') for r in rows}))
            with patch.multiple(cycle,D=d,INDEX=led,receipt=lambda r:r),patch.object(cycle,'local') as build,patch.object(cycle,'inspect_batch',return_value={'search':1}) as audit:
                stop=d/'stop_after_board'
                stop.touch()
                self.assertFalse(cycle.resume_prior(rows,3))
                self.assertFalse(build.called)
                stop.unlink()
                self.assertTrue(cycle.resume_prior(rows,3))
                self.assertEqual([a.args[0]['key'] for a in build.call_args_list],['0','2'])
                self.assertEqual([a.args[0] for a in audit.call_args_list],[1,2])
                self.assertEqual(audit.call_args_list[1].args[1],rows[2:4])
                self.assertEqual(audit.call_args_list[1].args[2],{'search':1})
                self.assertEqual(json.loads((d/'pending_recheck.json').read_bytes()),[])

    def test_hardware_scope_evidence(self):
        if self.run_isolated():return
        from .scope_scan import extract
        from .scope_tree import possible
        from .review import notice
        from .cache_trial import defs
        from .scope_bank import find
        text='<eagle version="7"><libraries><text>Copyright library</text></libraries>\n<plain><text>Copyright designer\nReleased under TAPR license</text></plain></eagle>'
        self.assertEqual(extract(text,'cad'),[[2,'Copyright designer Released under TAPR license']])
        self.assertTrue(possible('docs/HARDWARE.md'))
        self.assertTrue(possible('README.markdown'))
        self.assertFalse(possible('firmware/program.exe'))
        self.assertFalse(notice('CC-BY-SA-4.0 Attribution-ShareAlike 4.0 International Patent and trademark rights are not licensed under this Public License')[1])
        self.assertTrue(notice('CC-BY-SA-4.0 Attribution-ShareAlike 4.0 International. Hardware for personal use only.')[1])
        self.assertTrue(notice('This project is restricted to non-commercial use')[1])
        data='DEF A R 0 0 Y Y 1 F N\nALIAS A2\nENDDEF\n'
        self.assertEqual(set(defs(data)),{'A','A2'})
        with self.assertRaises(ValueError):defs(data+data)
        with TemporaryDirectory() as tmp:
            p=Path(tmp)/'working.kicad_pcb'
            raw=b'(kicad_pcb\n(title_block (comment 1 "Licensed under CERN-OHL-P v2")))'
            p.write_bytes(raw)
            m=dict(upstream_commit='a'*40,files=[dict(path=p.name,sha256=hashlib.sha256(raw).hexdigest(),source_url='pinned')])
            self.assertEqual(find('gloworm-vision/gloworm',p.parent,m,[])['line'],2)
            self.assertIsNone(find('gloworm-vision/gloworm',p.parent,m,[dict(restricted=True)]))
            self.assertIsNone(find('other/project',p.parent,m,[]))
            p.write_bytes(raw+b'\n')
            with self.assertRaises(ValueError):find('gloworm-vision/gloworm',p.parent,m,[])

    def test_repair_command_imports_full_inventory(self):
        if self.run_isolated():return
        from boards.ingestion.expansion import inventory,rematch
        self.assertIs(rematch.all_rows,inventory.all_rows)

    def test_distinguish_function_from_interface(self):
        if self.run_isolated():return
        from .classify import recommend
        def path(name,values):
            return recommend(dict(project=name,repository='x/'+name),
                dict(components={i:dict(value=s)for i,s in enumerate(values)},blocks=[]))[0]
        self.assertEqual(path('cm4-lvds-adapter',['CM4','SN65DSI84']),'adapter/display')
        self.assertEqual(path('pmod-i3c-sensor-board',['MMC5603NJ','SCL','BMA580','P3T1755DP']),'sensor')
        self.assertEqual(path('pmod-i3c-driver',['SCL','SN74LVC']),'interface/bus_adapter')
        self.assertEqual(path('PiicoDev-Colour-Sensor-VEML6040',['VEML6040']),'sensor/optical/colour')
        self.assertEqual(path('Neo6502PC-CPU',['RP2040','W65C02S6TQTG-14']),'controller/computer')
        self.assertEqual(path('USB-NeoHub',['CH334S']),'interface/usb_hub')
        self.assertEqual(path('UEXT-3TO5V',['SN74LVC2T45DCUR']),'interface/level_translation')
        self.assertEqual(path('industrial-ptc-bricklet',['MAX31865']),'sensor/temperature/rtd')
        self.assertEqual(path('industrial-ptc-bricklet',['R_100R']),'')
        self.assertEqual(path('optiga-tpm',['Conn_02x05']),'')
        self.assertEqual(path('optiga-tpm',['SLB9672X']),'security/tpm')

    def test_numeric_eagle_references_require_exact_pad_groups(self):
        from boards.functional_blocks.catalogue.intake.working import numeric_eagle_aliases
        from xml.etree.ElementTree import fromstring
        doc=fromstring('<drawing><board><elements><element name="1"/><element name="10"/>'
            '<element name="5V"/></elements><signals><signal name="P"><contactref element="1" pad="A"/>'
            '<contactref element="5V" pad="1"/><contactref element="5V" pad="1"/></signal><signal name="D"><contactref element="10" pad="A"/>'
            '</signal></signals></board></drawing>')
        pads={'UNK1':[dict(number='A',net='P')],'UNK10':[dict(number='A',net='D')],
              'UNK5V0':[dict(number='1',net='P')]}
        self.assertEqual(numeric_eagle_aliases(doc,pads,{}),{'1':'UNK1','10':'UNK10','5V':'UNK5V0'})
        pads['UNK10'][0]['net']='P'
        self.assertEqual(numeric_eagle_aliases(doc,pads,{'other':'UNK1'}),{'5V':'UNK5V0'})

    def test_chemical_subscripts_remain_legible_in_pdf(self):
        from boards.functional_blocks.catalogue.drawing.working import printable
        self.assertEqual(printable('CO\u2082 CH\u2084'),'CO2 CH4')

    def test_multi_root_sheet_includes_its_children_and_rejects_escapes(self):
        from kicad_agents.project_git_action import referenced_sheets, MissingSheetError
        import json
        with TemporaryDirectory() as temp:
            root=Path(temp)/'working.kicad_sch'
            pro=root.with_suffix('.kicad_pro')
            def roots(extra):
                pro.write_text(json.dumps(dict(schematic=dict(top_level_sheets=[
                    dict(filename=root.name),dict(filename=extra)]))))
            root.write_text('(kicad_sch)')
            roots('working_2.kicad_sch')
            with self.assertRaises(MissingSheetError):referenced_sheets(root)
            other=root.with_name('working_2.kicad_sch')
            other.write_text('(kicad_sch (sheet (property "Sheetfile" "child.kicad_sch")))')
            child=root.with_name('child.kicad_sch')
            self.assertEqual(referenced_sheets(root,supply=lambda p:p.write_text('(kicad_sch)')),
                             [other.resolve(),child.resolve()])
            for bad in ('../external.kicad_sch','working.kicad_sch','not-a-sheet.kicad_pcb'):
                roots(bad)
                with self.assertRaises(ValueError):referenced_sheets(root)

    def test_layer_repair_is_source_bound(self):
        from . import eagle_nets as en
        self.assertTrue(en.applies(en.BOARD,en.PIN))
        self.assertFalse(en.applies('different',en.PIN))
        self.assertFalse(en.applies(en.BOARD,{**en.PIN,'working.sch':'other'}))
        with TemporaryDirectory() as root:
            for n in en.PIN:(Path(root)/n).write_bytes(b'unreviewed')
            with self.assertRaisesRegex(ValueError,'Unreviewed'):
                en.restore(Path(root))
            self.assertEqual((Path(root)/'working.sch').read_bytes(),b'unreviewed')

    def test_pattern_needs_evidence_outside_library_name(self):
        if self.run_isolated():return
        from . import classify
        row=dict(project='RP2040',repository='owner/RP2040')
        doc=dict(components={'J1':dict(symbol='RP2040:Conn',footprint='RP2040:Header')},blocks=[])
        self.assertEqual(classify.recommend(row,doc),('',None))
        doc['components']['U1']=dict(value='RP2040')
        self.assertEqual(classify.recommend(row,doc)[0],'mcu/rp2040')

    def test_shield_uses_its_existing_public_family(self):
        from boards.functional_blocks.patterns.classification.working import canonical_block
        prefix=['functional_block','connector']
        self.assertEqual(canonical_block(prefix+['arduino','shield','mega']),
                         tuple(prefix+['arduino_shield','mega']))
        self.assertEqual(canonical_block(prefix+['arduino','nano']),tuple(prefix+['arduino','nano']))

    def test_group_parallel_passives_conserves_nested_evidence(self):
        from .bundles import consolidate
        def cap(sheet='root',copper='VIN'):
            return dict(sheet=sheet,pins=[dict(net='VIN',pcb_nets=[copper]),dict(net='GND',pcb_nets=['GND'])])
        parts=dict(C1=cap(),C2=cap(),C3=cap(copper='other'),C4=cap('child'),C5=cap())
        nodes=[['power_supply/bypass','Bypass',[r],'']for r in parts]
        nodes.append(['controller/microcontroller','Device',['U1'],''])
        data=dict(nodes=nodes,units={5:{'U1':['A']}},nested={'B5':[{'label':'Retain'}]},derivation={},
                  edges=[[0,5,'Input','VIN'],[1,5,'Input','VIN'],[0,1,'Local','GND']])
        result=consolidate(data,parts)
        self.assertEqual([n[2]for n in result['nodes']],[['C1','C2'],['C3'],['C4'],['C5'],['U1']])
        self.assertEqual(result['edges'],[[0,4,'VIN','VIN']])
        self.assertEqual(result['units'][4],data['units'][5])
        self.assertEqual(result['nested']['B4'],data['nested']['B5'])

    def test_eagle_single_pin_requires_all_sources(self):
        from .isolated_eagle import evidence
        from xml.etree import ElementTree as ET
        board="""<eagle><drawing><board><elements><element name="J1" library="L" package="P"/></elements>
        <signals><signal name="N$3"><contactref element="J1" pad="2"/></signal></signals></board></drawing></eagle>"""
        sheet="""<eagle><drawing><schematic><parts><part name="J1" library="L" deviceset="H" device=""/></parts>
        <libraries><library name="L"><devicesets><deviceset name="H"><devices><device name="" package="P">
        <connects><connect gate="A" pin="IN" pad="2"/></connects></device></devices></deviceset></devicesets></library></libraries>
        <sheets><sheet><nets><net name="N$3"><segment><pinref part="J1" pin="IN" gate="A"/>
        <wire/></segment></net></nets></sheet></sheets></schematic></drawing></eagle>"""
        def check(pcb=board,sch=sheet,count=1,alone=True):
            return evidence((ET.fromstring(sch),ET.fromstring(pcb)),
                dict(pin='2',name='IN',net='unconnected-(J1-IN-Pad2)'),'J1','N$3',
                [dict(kind='pad',reference='J1',number='2')]*count,{'N$3':('J1','2')} if alone else {})
        self.assertEqual(check()['pin'],'2')
        self.assertIsNone(check(count=2))
        self.assertIsNone(check(alone=False))
        for extra in ('<wire/>','<via/>','<polygon/>','<contactref element="R1" pad="1"/>'):
            self.assertIsNone(check(pcb=board.replace('</signal>',extra+'</signal>')))
        for original,wrong in [('pad="2"','pad="1"'),('package="P"','package="Q"'),
                               ('<wire/>','<label/>'),('<wire/>','<pinref part="J2" pin="A" gate="A"/>')]:
            self.assertIsNone(check(sch=sheet.replace(original,wrong)))

    def test_bus_entry_direction(self):
        from boards.ingestion.legacy_schematic.working import bus_entry
        buses=[(200,0,200,300)]
        wires=[(100,100,0,100)]
        for x,y,dx in [(100,100,'2.5400'),(200,200,'-2.5400')]:
            entry=bus_entry((x,y,300-x,300-y),buses,wires,['uuid','a'])
            self.assertEqual(entry[2],['size',dx,dx])
        for bad in ([],wires+[(0,200,200,200)]):
            with self.assertRaises(ValueError):bus_entry((100,100,200,200),buses,bad,['uuid','a'])

    def test_oval_drill_axes(self):
        from kicad_agents.pcb_copper import extract_copper
        from kicad_agents.kicad_sexpr import parse
        def measure(dimensions):
            board=parse('(kicad_pcb (footprint "battery" (at 0 0) (pad "1" thru_hole oval (at 0 0) (layers "*.Cu") (size 1.7 1.7) (drill oval '+dimensions+'))))')
            from .oval import expanded
            from kicad_agents.kicad_sexpr import document
            normalized=expanded(document(board).encode())
            return extract_copper(parse(normalized.decode()))['pads'][0]['drill']['size']
        self.assertEqual(measure('1'),[1.,1.])
        self.assertEqual(measure('1 (offset .1 0)'),[1.,1.])
        self.assertEqual(measure('1 1.3'),[1.,1.3])
        with self.assertRaises(ValueError):measure('(offset .1 0)')

    def test_hardware_scope(self):
        if self.run_isolated():return
        from .review import hardware_scope
        from .acquire import notice_path
        line='* Hardware is released under CERN Open Hardware Licence Version 2 - Strongly Reciprocal'
        old='- Hardware is with CERN OHL v1.2 license'
        self.assertEqual(hardware_scope('OLIMEX/a',line),'CERN-OHL-S-2.0')
        self.assertEqual(hardware_scope('OLIMEX/a',old),'CERN-OHL-1.2')
        self.assertIsNone(hardware_scope('other/a',old))
        self.assertIsNone(hardware_scope('OLIMEX/a',old+' except board'))
        self.assertIsNone(hardware_scope('OLIMEX/a',old+'\n'+line))
        self.assertIsNone(hardware_scope('OLIMEX/a',old.replace('Hardware','Firmware')))
        self.assertTrue(notice_path('LICENSE_HARDWARE'))
        self.assertFalse(notice_path('other/LICENSE_HARDWARE'))

    def test_edge_layer_is_not_a_board_outline(self):
        from .eligibility import missing_outline
        layout=b'(kicad_pcb (layers (44 "Edge.Cuts" user)) %s)'
        self.assertTrue(missing_outline(layout%b'(gr_rect (layer "Dwgs.User"))'))
        self.assertFalse(missing_outline(layout%b'(gr_arc (layer "Edge.Cuts"))'))
        self.assertFalse(missing_outline(layout%b'(footprint "x" (fp_line (layer "Edge.Cuts")))'))

    def test_single_module_example(self):
        from .eligibility import footprint_example
        text='# KiCad Symbol and Footprint for the Pro Micro RP2040'
        example=b'(kicad_pcb (footprint "a" (pad "1" smd rect (net 1 "unconnected-(A1-Pad1)"))))'
        self.assertTrue(footprint_example(example,[text]))
        self.assertFalse(footprint_example(example,['Generic header']))
        self.assertFalse(footprint_example(example.replace(b'unconnected-(A1-Pad1)',b'VCC'),[text]))
        for record in [b'(segment)',b'(footprint "b")',b'(gr_rect (layer "Edge.Cuts"))']:
            self.assertFalse(footprint_example(example[:-1]+record+b')',[text]))

    def test_specific_licence_signals(self):
        if self.run_isolated():return
        try:
            from .review import scope,notice
        except RuntimeError as exc:
            if 'isolated next_catalogue' not in str(exc):raise
            self.skipTest('Staging-only source acquisition')
        item=dict(file='upstream/1-README.md')
        text='* Open-Source and released under the [Creative Commons Attribution Share-Alike License](https://creativecommons.org/licenses/by-sa/4.0/).'
        self.assertEqual(scope(item,text),'CC-BY-SA')
        self.assertIsNone(scope(item,text.replace('by-sa','by-nc-sa')))
        self.assertIsNone(scope(item,'Images '+text))
        self.assertTrue(notice(text+'\\nFor non-commercial use only.')[1])
        self.assertTrue(notice(text.replace('by-sa','by-nc-sa'))[1])

    def test_sibling(self):
        files={'common/Keys.pretty/a.kicad_mod':b'(footprint "A")'}
        table='fp-lib-table'
        old=PREFIX+'../common/Keys.pretty'
        data=('(fp_lib_table (lib (name "Keys")(type "KiCad")(uri "'+old+'")))' ).encode()
        spec=resolve(files,PurePosixPath('pcb'),table,data)
        with TemporaryDirectory() as temp:
            folder=Path(temp)/'publish/original_converted'
            folder.mkdir(parents=True)
            copied={table:data,**{'shared/'+k:d for k,d in files.items()}}
            manifest=dict(local_libraries={table:spec},files=[])
            for rel,raw in copied.items():
                f=folder/rel
                f.parent.mkdir(exist_ok=True,parents=True)
                f.write_bytes(raw)
                manifest['files'].append(dict(path=rel,sha256=hashlib.sha256(raw).hexdigest()))
            relocate(folder,manifest)
            self.assertIn(PREFIX+'Keys.pretty',(folder/table).read_text())
            self.assertNotIn('../',(folder/table).read_text())
            self.assertEqual((folder/'Keys.pretty/a.kicad_mod').read_bytes(),next(iter(files.values())))
            self.assertEqual((folder/'shared/common/Keys.pretty/a.kicad_mod').read_bytes(),next(iter(files.values())))
        for bad in ('https://example.org/Keys.pretty', PREFIX+'../../common/Keys.pretty',PREFIX+'../missing/Keys.pretty'):
            with self.assertRaises(ValueError):
                resolve(files,PurePosixPath('pcb'),table,data.replace(old.encode(),bad.encode()))

    def test_layer_names(self):
        from mcp_server.images import working as images
        with TemporaryDirectory() as temp:
            folder=Path(temp)
            source=folder/'board.kicad_pcb'
            source.write_text('(kicad_pcb (layers (0 "F.Cu" signal "Front") (31 "B.Cu" signal "Back")))')
            for label in ('Front','Back'):(folder/('working-'+label+'.svg')).write_text('<svg/>')
            with patch.object(images,'find_kicad_cli',return_value='fake'),patch.object(images.subprocess,'run',return_value=SimpleNamespace(returncode=0)):
                result=images.plot(source,['F.Cu','B.Cu'],folder)
                self.assertEqual(result['F.Cu'].name,'working-Front.svg')
                self.assertEqual(result['B.Cu'].name,'working-Back.svg')
                with self.assertRaises(ValueError):images.plot(source,['F.Mask'],folder)

    def test_legacy_mounts_are_distinct(self):
        from boards.build.linked.fields import annotate,check_links
        from kicad_agents import kicad_sexpr as sx
        def hole(x):
            return sx.parse(f'(footprint "mount" (uuid "duplicate") (at {x} 1) (pad "" np_thru_hole circle))')
        items=[hole(2),hole(3)]
        original=sx.dumps(items)
        rows=[dict(oomp_id='test') for _ in items]
        annotate(items,rows,True)
        self.assertNotEqual(items[0][-1],items[1][-1])
        check_links(['kicad_pcb',*items],{'footprints':rows})
        self.assertEqual(sx.dumps(items),original)
        with self.assertRaises(ValueError):annotate([hole(2),hole(2)],rows,True)
        items[0][-1][1]='1'
        with self.assertRaises(ValueError):annotate(items,rows,True)

    def test_scope_and_restrictions(self):
        if self.run_isolated():return
        from .review import notice
        self.assertEqual(notice('CERN Open Hardware Licence v1.2 Preamble'),(['CERN-OHL'],False))
        self.assertIn('MIT',notice('Permission is hereby granted, free of charge, to any person obtaining\na copy')[0])
        for text in ['private-use only','NonCommercial 4.0','this hardware is not licensed','/by-nc-sa/4.0']:
            self.assertTrue(notice(text)[1],text)
        self.assertFalse(notice('Attribution 4.0 International ======= Patent and trademark rights are not licensed under this Public License')[1])
        self.assertFalse(notice('occasionally and noncommercially')[1])

    def test_hub_family(self):
        from boards.functional_blocks.patterns.classification.working import canonical_block
        base=['functional_block','communication']
        self.assertEqual(canonical_block(base+['usb','hub']),tuple(base+['usb_hub']))
        self.assertEqual(canonical_block(base+['usb','device']),tuple(base+['usb','device']))

    def test_superseded_drawings(self):
        from boards.build.linked.working import publish
        from boards.definitions.sources.working import checksum
        with TemporaryDirectory() as temp:
            folder=Path(temp)
            state=folder/'data_not_in_git/linked.json'
            state.parent.mkdir()
            normalized=folder/'oomp_normalized'
            normalized.mkdir()
            staging=folder/'stage'
            asset=staging/'presentation/TP1.svg'
            asset.parent.mkdir(parents=True)
            asset.write_bytes(b'first')
            publish(normalized,staging,state,'first')
            old=checksum(asset)
            empty=folder/'empty'
            empty.mkdir()
            target=normalized/'presentation/TP1.svg'
            target.write_bytes(b'manual')
            with self.assertRaises(ValueError):publish(normalized,empty,state,'new')
            self.assertEqual(target.read_bytes(),b'manual')
            target.write_bytes(b'first')
            publish(normalized,empty,state,'new')
            self.assertEqual((state.parent/'linked_history'/old).read_bytes(),b'first')
            self.assertFalse(target.exists())
            publish(normalized,empty,state,'new')

    def test_mixed_designators(self):
        from kicad_agents.project_summary_agent import _natural_reference_key
        self.assertEqual(sorted(['R10','R2','3V3','1'],key=_natural_reference_key),['1','3V3','R2','R10'])

    def test_diagram_aliases(self):
        from boards.functional_blocks.catalogue.partition.working import diagram_edges
        a,b='Net-(Jack-PadG)','Net-(Amp-OUT-)'
        parts={ref:dict(pins=[dict(pin='2',unit='A',net=b,pcb_nets=[a])]) for ref in ('U1','J1','J2')}
        edges=[[0,1,'Return',a]]
        self.assertEqual(diagram_edges(edges,parts),([[0,1,'Return',b]],{a:b}))
        self.assertEqual(edges[0][-1],a)
        parts['U1']['pins'][0]['net']='GND'
        self.assertEqual(diagram_edges(edges,parts),(edges,{}))

    def test_legacy_recovery(self):
        from .legacy_review import eligible
        old=dict(path='v1/a.kicad_pcb',decision='hold',error='Review alternate basenames, legacy sheets or missing CAD pair')
        files={'v1/a.kicad_pcb','v1/a.sch','v1/a.pro'}
        self.assertTrue(eligible(old,files))
        self.assertFalse(eligible(old,files-{'v1/a.pro'}))
        self.assertFalse(eligible(dict(old,proposed_id='reviewed'),files))
        self.assertFalse(eligible(dict(old,error='scope'),files))
        self.assertFalse(eligible(old,files|{'v1/a.kicad_sch'}))

    def test_receipt_veto(self):
        if self.run_isolated():return
        from project_config import ROOT
        if ROOT.name!='next_catalogue' or ROOT.parent.name!='data_not_in_git':
            self.skipTest('Staging-only source acquisition guard')
        from . import acquire
        with TemporaryDirectory() as temp,patch.object(acquire,'RECEIPTS',Path(temp)):
            v=dict(key='test',proposed_id='board',decision='hold',error='unverified scope')
            acquire.put(Path(temp)/'test.json',v)
            self.assertEqual(acquire.prepare(dict(key='test')),v)

    def test_notice_scope(self):
        if self.run_isolated():return
        from project_config import ROOT
        if ROOT.name!='next_catalogue' or ROOT.parent.name!='data_not_in_git':
            self.skipTest('Staged licence review')
        from .review import notice
        title='Attribution-ShareAlike 4.0 International ======'
        clause=' Patent and trademark rights are not licensed under this Public License.'
        self.assertEqual(notice(title+clause),(['CC-BY-SA'],False))
        self.assertTrue(notice(title+clause+' Firmware is not licensed.')[1])
        self.assertTrue(notice(title.replace('Attribution-','Attribution-NonCommercial-'))[1])
        self.assertTrue(notice(title+' Personal use only.')[1])

    def test_single_legacy_class(self):
        from boards.ingestion.legacy_schematic.working import project_settings
        with TemporaryDirectory() as temp:
            root=Path(temp)
            pro=root/'a.pro'
            pcb=root/'a.kicad_pcb'
            pro.write_text('[pcbnew]\n')
            base='(net_class Default "name" (clearance 0.2) (trace_width 0.25) (via_dia 0.8) (via_drill 0.4) (uvia_dia 0.3) (uvia_drill 0.1))'
            pcb.write_text('(kicad_pcb '+base+')')
            actual=project_settings(pro,pcb)['net_settings']['classes']
            self.assertEqual(actual,[dict(name='Default',clearance=.2,track_width=.25,via_diameter=.8,
                                   via_drill=.4,microvia_diameter=.3,microvia_drill=.1)])
            for text in ['',base+base,base.replace('Default','custom'),base.replace('(via_dia 0.8)',''),base.replace('0.25','unknown')]:
                pcb.write_text('(kicad_pcb '+text+')')
                with self.assertRaises(ValueError):project_settings(pro,pcb)

            pcb.write_text('(kicad_pcb '+base[:-1]+' (diff_pair_width 0.4) (diff_pair_gap 0.25)))')
            result=project_settings(pro,pcb)['net_settings']['classes'][0]
            self.assertEqual(result,{**actual[0],'diff_pair_width':.4,'diff_pair_gap':.25})
            for fields in ['(diff_pair_width 0.4)','(diff_pair_gap 0.2)','(diff_pair_width 0.4) (diff_pair_gap ?)']:
                pcb.write_text('(kicad_pcb '+base[:-1]+' '+fields+'))')
                with self.assertRaises(ValueError):project_settings(pro,pcb)

    def test_sibling_identity(self):
        if self.run_isolated():return
        from .inventory import check_rows,make_row
        def entry(path):
            return dict(make_row('vendor/boards',path,'1'*40),blob='2'*40)
        first=dict(entry('main.kicad_pcb'),rank=1,batch=1)
        extra=dict(entry('other.kicad_pcb'),rank=2,batch=2,lane='siblings')
        check_rows([first],[extra])
        for delta in [dict(rank=3),dict(batch=1),dict(path=first['path']),dict(key=first['key']),
                      dict(repository='other/boards'),dict(revision_sha='3'*40),dict(blob='')]:
            with self.assertRaises(ValueError):check_rows([first],[dict(extra,**delta)])

    def test_mount_masks(self):
        from boards.ingestion.legacy_board.working import restore_mount_layers
        def geometry(layers,net=''):
            pad=['1',net,0,3,3,layers]
            return dict(routes=[],edges=[],zones=[],components=[['H1','hole','MountingHole:3',0,1,2,[pad]]])
        with TemporaryDirectory() as temp:
            pcb=Path(temp)/'working.kicad_pcb'
            raw='(kicad_pcb (footprint "MountingHole:3" (pad "1" thru_hole circle (layers "*.Cu"))))'
            pcb.write_text(raw)
            for net in ['GND','test']:
                self.assertFalse(restore_mount_layers(pcb,geometry([0,2],net),geometry([0,2,4],net)))
            self.assertFalse(restore_mount_layers(pcb,geometry([0,2]),dict(geometry([0,2,4]),routes=[1])))
            self.assertEqual(pcb.read_text(),raw)
            self.assertEqual(restore_mount_layers(pcb,geometry([0,2]),geometry([0,2,4])),1)
            self.assertIn('"F.Cu" "B.Cu"',pcb.read_text())

    def test_cached_alias(self):
        from boards.ingestion.legacy_schematic.working import cached_alias
        from kicad_agents import kicad_sexpr as sx
        base=sx.parse('(symbol "base" (property "Value" "base") (symbol "base_1_1" (pin input line)))')
        child=sx.parse('(symbol "part" (extends "base") (property "Value" "part"))')
        def resolved(source,alias):
            return cached_alias('part',dict(base=source,part=alias))
        out=resolved(base,child)
        self.assertEqual([out[1],out[2][2],out[3][1]],['part','part','part_1_1'])
        self.assertEqual(base[3][1],'base_1_1')
        for parent,part in [(base,child+[['pin']]),(base+[['power']],child),(None,child),(base,child[:-1])]:
            with self.assertRaises(ValueError):resolved(parent,part)

    def test_provisional_membership(self):
        if self.run_isolated():return
        from . import cycle
        from hashlib import md5
        v={'proposed_id':'new_test'}
        short=md5(b'new_test',usedforsecurity=False).hexdigest()[:6]
        with TemporaryDirectory() as temp,patch.object(cycle,'ROOT',Path(temp)):
            path=Path(temp)/'config/functional_blocks/pattern_membership.yaml'
            path.parent.mkdir(parents=True)
            initial=b'adapter: [aaaaaa]\n'
            path.write_bytes(initial)
            with self.assertRaisesRegex(ValueError,'failure'):
                with cycle.provisional_membership(v):
                    path.write_text(f'adapter: [aaaaaa, "{short}"]')
                    raise ValueError('failure')
            self.assertEqual(path.read_bytes(),initial)
            with self.assertRaisesRegex(ValueError,'Concurrent'):
                with cycle.provisional_membership(v):
                    path.write_text(f'adapter: [aaaaaa, "{short}", bbbbbb]')
                    raise ValueError('failure')
            self.assertIn('bbbbbb',path.read_text())

    def test_git_tree(self):
        from .git_tree import entries
        row=lambda mode,name: mode.encode()+b' blob '+b'a'*40+b'\t'+name.encode()+b'\0'
        sample=row('100755','path/board.kicad_pcb')+row('120000','link.sch')+row('100644','file with spaces.sch')
        self.assertEqual(list(entries(sample)),[('path/board.kicad_pcb','a'*40),('file with spaces.sch','a'*40)])

    def test_cache_power_alias(self):
        from boards.ingestion.legacy_schematic.working import power_alias
        import copy
        pin=['pin','power_in','line',['length','0'],['hide','yes'],['name','+3V3']]
        lib=['symbol','power_+3.3V',['power'],['symbol','unit',pin]]
        self.assertEqual(power_alias('power:+3.3V','#PWR1',lib,'+3.3V'),'+3V3')
        self.assertEqual(power_alias('power:+3.3V','U1',lib,'+3.3V'),'+3.3V')
        self.assertEqual(power_alias('power:+3.3V','#PWR1',lib,'VCC'),'VCC')
        pin[-1][-1]='VCC'
        self.assertEqual(power_alias('power:+3.3V','#PWR1',lib,'+3.3V'),'+3.3V')

    def test_duplicate_copper(self):
        from boards.ingestion.expansion.eligibility import repeated_legacy_refs
        from kicad_agents.kicad_sexpr import parse
        unit='(module a (fp_text reference J1) (pad 1 thru_hole circle (net 1 VCC)))'
        board=parse('(kicad_pcb '+unit+unit+')')
        self.assertEqual(repeated_legacy_refs(board,'L Conn J1\n'),{'J1':2})
        self.assertEqual(repeated_legacy_refs(board,'L Conn J2\n'),{})

    def test_untrusted_sheet_dimensions(self):
        from boards.build.sheets.working import export
        with self.assertRaises(ValueError):export('unused',[('svg','p','10;quit',30)])


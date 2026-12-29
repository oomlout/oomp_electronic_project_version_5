"""Confirm the exact boundaries of the additional component matching rules."""
import unittest
from types import SimpleNamespace
from boards.matching.structured.working import resolve
from boards.cad.features.working import fabricated_contact_reason


class CatalogueMatching(unittest.TestCase):
    def test_package_contradictions_do_not_accept_exact_value(self):
        from kicad_agents.oomp_matching_agent import match_component,proposed_oomp_id
        for ref,symbol,value,fp,reason in [
            ('D2','Diode:BAT54W','BAT54W','Package_TO_SOT_SMD:SOT-23','two terminals'),
            ('LED4','working-eagle-import:LED0603','BLUE 0402','working-import-fps:LED-0603','LED package'),
            ('C2','working-eagle-import:CAP_POL1206','10uF 6.3V A TANT','working-import-fps:EIA3216','Polarized')]:
            with self.subTest(ref=ref):
                u=dict(library_id=symbol,properties={'Value':value,'Footprint':fp})
                c=dict(reference=ref,schematic=dict(units=[u]),pcb=dict(library_id=fp,pads=[dict(number='1'),dict(number='2')]))
                target=proposed_oomp_id(c)
                self.assertTrue(target)
                index=SimpleNamespace(by_id={target:{}})
                result=match_component(index,c)
                self.assertFalse(result['accepted'])
                self.assertIn(reason,result['reasons'][0])
                self.assertIsNone(result['proposed_oomp_id'])
                self.assertTrue(match_component(index,c,{ref:target})['accepted'])

    def test_chipled_0805_requires_polarity_and_measured_lands(self):
        from kicad_agents.oomp_assembly import registration
        part='electronic_led_0805'
        master=['footprint',part,['pad','1','smd','rect',['at','-0.9375','0']],
                ['pad','2','smd','rect',['at','0.9375','0']]]
        fp=['footprint','working-import-fps:CHIPLED_0805',['layer','F.Cu'],
            ['pad','A','smd','rect',['at','0','1.05'],['size','1.2','1.2']],
            ['pad','C','smd','rect',['at','0','-1.05'],['size','1.2','1.2']]]
        self.assertEqual(registration(master,fp,part),(0j,90,0.1125))
        fp[-1][-1][-1]='1.1'
        with self.assertRaises(ValueError):registration(master,fp,part)

    def test_diode_suffix_is_not_a_substring(self):
        from kicad_agents.oomp_matching_agent import proposed_oomp_id
        def selected(code,body,symbol='',mpn='',copper=''):
            unit=dict(library_id=symbol,properties={'Value':code,'Footprint':'Diode_SMD:D_SOD-'+body,'MPN':mpn})
            item=dict(reference='D1',schematic=dict(units=[unit]),pcb=dict(library_id=copper))
            return proposed_oomp_id(item)
        self.assertIn('_sod_323_',selected('1N4148WS','323'))
        self.assertIn('_sod_123_',selected('1N4148W','123'))
        self.assertIn('_sod_523f_',selected('1N4148WT','523','Diode:1N4148WS'))
        self.assertFalse(selected('1N4148WS','323F','Diode:1N4148W'))
        self.assertFalse(selected('1N4148WS','123'))
        self.assertFalse(selected('1N4148W','323'))
        self.assertFalse(selected('1N4148WS','323',mpn='1N4148W'))
        self.assertFalse(selected('1N4148WS','323',copper='Diode_SMD:D_SOD-123'))
        self.assertFalse(selected('1N4148WT','123'))

    def test_single_pin_needs_measured_outline(self):
        from kicad_agents.oomp_assembly import registration
        k='electronic_connector_header_2_54_mm_pitch_through_hole_1_pin'
        def shape(name, points, layer):
            fp=['footprint',name,['layer','F.Cu'],
                ['pad','1','thru_hole','circle',['at','0','0'],['drill','1']]]
            for a,b in zip(points,points[1:]+points[:1]):
                fp.append(['fp_line',['start',*a],['end',*b],['layer',layer]])
            return fp
        r=1.27
        h=r/2
        same=shape(k,[(-r,-h),(-h,-r),(r,-r),(r,r),(-r,r)],'F.Fab')
        target=shape('1X01',[(-r,-h),(-h,-r),(h,-r),(r,-h),(r,h),(h,r),(-h,r),(-r,h)],'F.SilkS')
        self.assertEqual(registration(same,target,k),(0j,0,0))
        with self.assertRaises(ValueError):registration(same,target,'unknown')
        with self.assertRaises(ValueError):registration(same,target[:-1],k)
        target[3][-1][1]='1.6'
        with self.assertRaises(ValueError):registration(same,target,k)

    def test_led_cathode_and_anode_by_pad_geometry(self):
        from kicad_agents.oomp_assembly import registration
        led=['footprint','electronic_led_0603',['pad','1','smd','rect',['at','-0.7875','0']],
             ['pad','2','smd','rect',['at','0.7875','0']]]
        actual=['footprint','working-import-fps:C0603_1',['layer','F.Cu'],
                ['pad','A','smd','rect',['at','0','0.75']],['pad','C','smd','rect',['at','0','-0.75']]]
        self.assertEqual(registration(led,actual,'electronic_led_0603_red'),(0j,90,0.0375))
        with self.assertRaises(ValueError):registration(led,actual,'electronic_capacitor_0603')
        actual[-1][-1][-1]='-0.35'
        with self.assertRaises(ValueError):registration(led,actual,'electronic_led_0603_red')

    def test_led_named_jumper_stays_a_board_feature(self):
        item=dict(library_id='working-eagle-import:JUMPER3-0402')
        pcb=dict(reference='LED+0',library_id='working-import-fps:JUMPER3-0402',value='JUMPER3-0402',
                 pads=[dict(number=str(i),size=dict(x=.8,y=.9),type='smd',local_position=dict(x=0,y=y))
                       for i,y in enumerate([-1.1,0,1.1],1)])
        self.assertIn('solder jumper',fabricated_contact_reason(item,pcb))
        self.assertIsNone(fabricated_contact_reason(dict(item,mpn='real part'),pcb))
        self.assertIsNone(fabricated_contact_reason(dict(item,library_id='LED'),pcb))
        pcb['pads'][0]['local_position']['y']=-.5
        self.assertIsNone(fabricated_contact_reason(item,pcb))

    def test_mirrored_solder_jumpers_need_reverse_side_evidence(self):
        name='JUMPER3-0603-NC'
        item=dict(library_id='working-eagle-import:'+name)
        pcb=dict(reference='LED-0',library_id='working-import-fps:JUMPER3-0603_NC',value=name,
                 pads=[dict(number=str(i),size=dict(x=w,y=1.25),type='smd',layers=['B.Cu','B.Mask'],
                            local_position=dict(x=0,y=y))
                       for i,(y,w) in enumerate([(1.4,1.25),(0,1),(-1.4,1.25)],1)])
        self.assertIn('solder jumper',fabricated_contact_reason(item,pcb))
        pcb['pads'][1]['layers']=['F.Cu']
        self.assertIsNone(fabricated_contact_reason(item,pcb))
        pcb['pads'][1]['layers']=['B.Cu']
        pcb['pads'][0]['local_position']['y']=1.3
        self.assertIsNone(fabricated_contact_reason(item,pcb))

    def test_passer_alignment_marks(self):
        pad=dict(number='X',type='smd',layers=['F.Cu'],shape='roundrect',net=None,size=dict(x=.7,y=.7))
        pcb=dict(reference='X1',library_id='working-import-fps:PASSER_07MM',value='PASSER-07',pads=[pad])
        self.assertIn('registration mark',fabricated_contact_reason({},pcb))
        self.assertIn('registration mark',fabricated_contact_reason({},dict(pcb,library_id='PASSER',value='PASSER')))
        self.assertTrue(fabricated_contact_reason({},dict(pcb,pads=[dict(pad,layers=['B.Cu'])])))
        larger=dict(pad,size=dict(x=.762,y=.762))
        self.assertIsNone(fabricated_contact_reason({},dict(pcb,pads=[larger])))
        self.assertIn('0.762 mm',fabricated_contact_reason({},dict(pcb,pads=[larger],library_id='PASSER',value='PASSER')))
        for delta in [dict(net='SIG'),dict(number='P'),dict(size=dict(x=1,y=1)),dict(layers=['F.Cu','F.Paste'])]:
            self.assertIsNone(fabricated_contact_reason({},dict(pcb,pads=[{**pad,**delta}])))
        self.assertIsNone(fabricated_contact_reason({'mpn':'ID'},pcb))

    def test_exact_order(self):
        from boards.matching.structured.working import exact_order,ORDER_CODES
        for code,(name,symbol,fp,makers,names,positions,dimensions) in ORDER_CODES.items():
            idx=SimpleNamespace(by_id={name:{}})
            fields=dict(value=code,library_id=symbol,footprint=fp,manufacturer=makers[-1],mpn='')
            pins=[dict(number=str(i+1),name=value) for i,value in enumerate(names)]
            pads=[dict(number=p['number'],pin_function=p['name'],local_position=dict(x=x,y=-y),
                       size=dict(x=dimensions[0],y=dimensions[1]),type='smd') for p,(x,y) in zip(pins,positions)]
            pcb=dict(library_id=fp,layer='B.Cu',value=code,pads=pads)
            item=dict(pcb=pcb,schematic=dict(units=[dict(pins=pins)]),
                      connectivity_cross_check=dict(available=True,disagree_count=0))
            self.assertEqual(exact_order(idx,fields,item)['oomp_id'],name)
            self.assertIsNone(exact_order(idx,dict(fields,manufacturer='other'),item))
            self.assertIsNone(exact_order(idx,dict(fields,mpn='other'),item))
            self.assertIsNone(exact_order(idx,fields,dict(item,pcb=dict(pcb,layer='F.Cu'))))
            self.assertFalse(exact_order(idx,fields,dict(item,connectivity_cross_check={'disagree_count':1,'available':True}))['accepted'])
            pads[0]['pin_function']='wrong'
            self.assertIsNone(exact_order(idx,fields,item))

    def test_test_point_pad(self):
        for name,width in [('TP_SMD_0.75mm',0.75),('TP-D35MIL',0.889)]:
            pad=dict(number='1',type='smd',size=dict(x=width,y=width),layers=['F.Cu','F.Mask'])
            board=dict(library_id='vendor:'+name,pads=[pad])
            self.assertTrue(fabricated_contact_reason({},board))
            self.assertFalse(fabricated_contact_reason(dict(mpn='metal loop'),board))
            for variant in [dict(pad,layers=['F.Cu','F.Mask','F.Paste']),dict(pad,number='2'),
                            dict(pad,size={'x':width+0.2,'y':width}),dict(pad,type='thru_hole')]:
                self.assertFalse(fabricated_contact_reason({},dict(board,pads=[variant])))

    def test_structured_labels(self):
        index=SimpleNamespace(by_id={'electronic_resistor_0402_4700_ohm':1,
                                     'electronic_capacitor_0402_1_micro_farad':1})
        pads=[dict(type='smd',number=str(num),local_position=dict(x=x,y=0)) for num,x in [(1,-0.48),(2,0.48)]]
        def proposed(value,contacts=pads,cross=None):
            kind='resistor' if value.startswith('R_') else 'capacitor'
            prefix='antmicroResistors0402:' if kind=='resistor' else 'antmicroCapacitorsmisc:'
            fields=dict(value=value,footprint='antmicro-footprints:'+value[0]+'_0402_1005Metric',library_id=prefix+value)
            return resolve(index,fields,kind,'0402',contacts,cross or {})
        self.assertTrue(proposed('R_4k7_0402')['accepted'])
        self.assertTrue(proposed('C_1u_0402')['accepted'])
        self.assertFalse(proposed('C_1u_25V_0402')['accepted'])
        self.assertFalse(proposed('R_4k7_0.1%_0402')['accepted'])
        self.assertFalse(proposed('R_4k7_0402',cross=dict(disagree_count=1))['accepted'])
        self.assertIsNone(proposed('R_4k7_0603'))
        self.assertIsNone(proposed('R_4k7_0402',pads[:1]))
        self.assertIsNone(proposed('R_4k7_0402',[pads[0],dict(pads[1],local_position=dict(x=3,y=0))]))
        self.assertIsNone(proposed('R_4k7_0402_DNP'))


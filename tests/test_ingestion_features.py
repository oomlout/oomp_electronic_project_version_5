import pytest
from boards.cad.features.working import reviewed_features
from boards.cad.connectors.working import connector


def test_anonymous_card_contacts_use_analysis_keys():
    from boards.cad.working import resolved_reference
    fp = dict(reference="",uuid="5A20D17E")
    key = "board_only_5A20D17E"
    reviewed = {key:dict(status="not_applicable")}
    assert resolved_reference(fp,reviewed,{}) == key
    assert resolved_reference(fp,{}, {key:dict(include=True)}) == key
    assert resolved_reference(fp,{}, {}) == ""
    assert resolved_reference(dict(fp,reference="B1"),reviewed,{}) == "B1"
    assert resolved_reference(dict(fp,uuid=""),reviewed,{}) == ""
    assert resolved_reference(dict(fp,uuid="5A20D17E-1234"),reviewed,{}) == key


@pytest.mark.parametrize("package",["MICROSHIELD","MICROSHIELD_DIM"])
def test_microshield_two_distinct_unconnected_anchors(package):
    from kicad_agents.kicad_processing_agent import _mounting_hole_records
    def plated(number,dia):
        return dict(number=number,type="thru_hole",net=None,
                    drill=dict(available=True,x=dia,y=dia,diameter=dia))
    signals=[plated(str(i),1) for i in range(1,29)]
    anchors=[plated("P$1",2.5),plated("P$2",2.5)]
    def classify(rows):
        return _mounting_hole_records(rows,"MS1","working-import-fps:"+package)
    assert len(classify(signals+anchors))==2
    assert not any(p["is_mounting_hole"] for p in signals)
    assert not classify(signals[1:]+anchors)
    assert not classify(signals+[anchors[0],plated("P$2",1)])
    assert not classify(signals+[anchors[0],dict(anchors[1],net="SDA")])


def test_sparkfun_plated_standoff_preserves_ground_strap_net():
    from kicad_agents.kicad_processing_agent import _mounting_hole_records
    pad = dict(number="P1",type="thru_hole",net="N$2",
               drill=dict(available=True,x=3.2,y=3.2,diameter=3.2))
    footprint = "working-import-fps:STANDOFF-ELECTRICAL"
    result = _mounting_hole_records([dict(pad)],"S1",footprint)
    assert len(result)==1
    assert (result[0]["role"],result[0]["plating"],result[0]["net"])==("mounting","plated","N$2")
    assert not _mounting_hole_records([dict(pad)],"S1",footprint+"-CONNECTOR")
    assert not _mounting_hole_records([dict(pad),dict(pad,number="P2")],"J1",footprint)


def test_eagle_auto_names_do_not_turn_electrical_contacts_into_drills():
    from kicad_agents.kicad_processing_agent import _mounting_hole_records
    def plated(number):
        return dict(number=number,type="thru_hole",net="GND",drill=dict(available=True,x=1,y=1))
    for name,count in (("AXIAL-0.3",2),("2X3_POGO",6),("STOMP-SWITCH-3PDT",9),("DIP",14)):
        pads=[plated(f"P${i+1}") for i in range(count)]
        assert _mounting_hole_records(pads,"J1","working-import-fps:"+name)==[]
        assert all(not p["is_mounting_hole"] for p in pads)
    shell=[plated(f"P${i}") for i in range(1,5)]
    for name,count in (("USB_C_VERTICAL",16),("HDMI_MOLEX_47151-0001",19)):
        contacts=[dict(type="smd",number=str(i+1)) for i in range(count)]
        holes=_mounting_hole_records(shell+contacts,"X1","lib:"+name)
        assert len(holes)==4 and all(h["role"]=="shield_mount" for h in holes)
        assert not _mounting_hole_records(shell,"X1","lib:"+name)
    pads=shell[:2]+[plated(str(i+1)) for i in range(28)]
    assert len(_mounting_hole_records(pads,"MS1","lib:FEATHERWING_DIM"))==2
    assert not _mounting_hole_records(pads,"J1","lib:unreviewed")


def test_printed_jumper_and_probe_patterns_require_pad_evidence():
    from kicad_agents.oomp_matching_agent import _pcb_feature_reason
    from kicad_agents.production_jlc_agent import _automatic_skip_reasons
    def lands(n, kind="smd", drill=None):
        return [dict(number=str(i+1),type=kind,drill={"diameter":drill}) for i in range(n)]
    for name,n in (("PAD-JUMPER-2-NO_YES_SILK",2),("SJ_2S_NO_NS",2),("SJ_2S-NOTRACE",2),("SJ_3",3),("SJ_3_PASTE2&3",3),
                   ("PAD-JUMPER-3-2OF3_NC_BY_PASTE_YES_SILK_FULL_BOX",3)):
        pcb=dict(library_id="lib:"+name,pads=lands(n))
        assert _pcb_feature_reason({},pcb)
        assert _automatic_skip_reasons("JP1",pcb)
        assert not _pcb_feature_reason({},dict(pcb,pads=lands(n,"thru_hole")))
        assert not _pcb_feature_reason({},dict(pcb,pads=lands(n+1)))
    probe=dict(library_id="lib:2X3_TEST_POINTS",pads=lands(6,"thru_hole",0.508))
    for name in ("PAD.03X.05","PAD-1.5X2.0"):
        point=dict(library_id="lib:"+name,pads=[dict(type="smd",number="P$1")])
        assert _automatic_skip_reasons("TP1",point)
        assert _pcb_feature_reason({"reference":"TP1"},point)
        assert not _pcb_feature_reason({"reference":"J1"},point)
        assert not _pcb_feature_reason({"reference":"TP1"},dict(point,pads=lands(1)))
        assert not _pcb_feature_reason({"reference":"TP1"},dict(point,pads=point["pads"]*2))
    assert _pcb_feature_reason({},probe)
    assert not _pcb_feature_reason({},dict(probe,pads=lands(6,"thru_hole",1.0)))
    pads=lands(2,"thru_hole")+[dict(number="P$1",type="smd")]
    assert _pcb_feature_reason({},dict(library_id="lib:PTH-JUMPER-NC_BOTTOM_NO_SILK",pads=pads))
    pads[-1]["net"]="SIG"
    assert not _pcb_feature_reason({},dict(library_id="lib:PTH-JUMPER-NC_BOTTOM_NO_SILK",pads=pads))


def test_alignment_marks_and_solder_lands_are_not_connectors():
    for name in ("FIDUCIAL-1X2", "MICRO-FIDUCIAL", "FIDUCIAL-1X2.5", "SJ_2S", "SJ_2S-NO", "SJ_2S_NO_NS"):
        fp = dict(reference="JP4",library_id="lib:"+name,value="")
        assert not connector(fp,{"status":"not_applicable"},{})
        assert connector(fp,{},{"JP4":{"include":True}})
    assert connector(dict(reference="JP1",library_id="lib:1X04",value="DNP"),{"status":"not_applicable"},{})
    assert connector(dict(reference="J8",library_id="lib:2X3_TEST_POINTS",value="AVR_SPI_PROG_3X2TESTPOINTS"),
                     {"status":"not_applicable"},{"J8":{"include":True}})


def test_sewn_terminals_survive_eagle_package_renaming():
    from boards.cad.features.working import sew_contact
    from kicad_agents.production_jlc_agent import _automatic_skip_reasons
    pad=dict(number="1",type="thru_hole",drill=dict(diameter=2.2))
    for suffix in ("","_1","_2"):
        fp=dict(reference="BATT+0",value="SEWTAP6",pads=[pad],
                library_id="lib:PETAL-SMALL-2SIDE"+suffix)
        assert sew_contact(fp)
        assert _automatic_skip_reasons("BATT+0",fp)
        assert connector(fp,{"status":"not_applicable"}, {})
        assert not connector(fp,{}, {"BATT+0":{"include":False}})
        assert not sew_contact(dict(fp,pads=[pad,pad]))
        assert not sew_contact(dict(fp,pads=[dict(pad,drill={"diameter":1})]))
        assert not sew_contact(dict(fp,value="HEADER"))


@pytest.mark.parametrize("package,value,pin,diameter", [
    ("SEWINGTAP_0.5_1","SEWTAP0.5IN","TAP",1.2),
    ("SEWINGTAP_2.0","SEWTAP-2.0IN","P$1",1.5),
    ("SEWALLI","SEWTAP-ALLIGATOR","P$1",3.2),
    ("PCB_ALLI","SEWTAPPCB_ALLIGATOR","P$1",3.2),
    ("PCB_ALLI_LONG","SEWTAP_ALLILONG","P$1",3.2),
])
def test_flora_and_gemma_contacts_are_visible_and_not_purchased(package,value,pin,diameter):
    from boards.cad.features.working import sew_contact
    from kicad_agents.production_jlc_agent import _automatic_skip_reasons
    from kicad_agents.kicad_processing_agent import _mounting_hole_records
    pad=dict(number=pin,type="thru_hole",net="SDA",drill=dict(available=True,diameter=diameter,x=diameter,y=diameter))
    fp=dict(reference="SDA1",value=value,library_id="lib:"+package,pads=[pad])
    assert not _mounting_hole_records([pad],"SDA1",fp["library_id"])
    assert sew_contact(fp) and _automatic_skip_reasons("SDA1",fp)
    assert connector(fp,{"status":"not_applicable"}, {})
    assert not sew_contact(dict(fp,pads=[dict(pad,number="2")]))
    assert not sew_contact(dict(fp,pads=[dict(pad,type="np_thru_hole")]))
    assert not sew_contact(dict(fp,value="HEADER"))


@pytest.mark.parametrize("pkg,value,pins,size",[
    ("SMT-JUMPER_2_NO_NO-SILK","Ant Sel","1 2",(.635,1.27)),
    ("SJ_3_PASTE1&2&3","","1 2 3",(.635,1.27)),
    ("TP15R","PTR1TP15R","TP",(1.5,1.5)),
    ("TESTPOINT_RECT_1X3MM","","P$1",(3,1.5)),
    ("TESTPOINT_PLUS_1X3MM","","P$1",(.5,.5)),
    ("TESTPOINT_MINUS_1X3MM","","P$1",(.5,.5)),
    ("PAD-0.008","PAD","P$1",(.2032,.2032)),
    ("P1-13","TPPAD1-13","TP",(2.159,2.159)),
])
def test_copper_features_require_the_reviewed_geometry(pkg,value,pins,size):
    from kicad_agents.production_jlc_agent import _automatic_skip_reasons
    pads=[dict(type="thru_hole" if pkg=="P1-13" else "smd",number=n,
               size=dict(x=size[0],y=size[1]),drill=dict(diameter=1.3208)) for n in pins.split()]
    fp=dict(library_id="working-import-fps:"+pkg,value=value,pads=pads)
    assert _automatic_skip_reasons("TP1",fp)
    assert not _automatic_skip_reasons("TP1",dict(fp,pads=pads+pads))
    assert not _automatic_skip_reasons("TP1",dict(fp,pads=[dict(p,size={"x":1,"y":1}) for p in pads]))
    assert not _automatic_skip_reasons("TP1",dict(fp,library_id="lib:2X3_POGO"))


def test_flora_address_link_requires_three_smd_lands():
    from kicad_agents.oomp_matching_agent import _pcb_feature_reason
    pads=[dict(number=str(i),type="smd") for i in (1,2,3)]
    fp=dict(library_id="lib:SJ_2",pads=pads)
    assert _pcb_feature_reason({},fp)
    assert not _pcb_feature_reason({},dict(fp,pads=pads[:2]))
    assert not _pcb_feature_reason({},dict(fp,pads=pads+[pads[0]]))


def test_connector_package_identity_before_reference_prefix():
    for name in ("XTAL3215","SOIC8_150MIL","PVQFN-16_3MM","Crystal_SMD_3225-4Pin_3.2x2.5mm"):
        fp = dict(reference="X1",value="",library_id="lib:"+name)
        assert not connector(fp,{}, {})
        assert connector(fp,{}, {"X1":{"include":True}})
    assert connector(dict(reference="X1",value="",library_id="lib:DB9"),{}, {})
    for name in ("MICROBIT_EDGE","DUEMILANOVE_VIAS","UNO_R3_SHIELD_NOLABELS",
                 "RASBERRYPI_SHIELD","FPC_CONN_1MM_DUAL_4P_MT"):
        fp = dict(reference="U1",value="",library_id="lib:"+name)
        assert connector(fp,{}, {})
        assert not connector(fp,{}, {"U1":{"include":False}})
    assert not connector(dict(reference="MS1",value="",library_id="lib:FEATHERWING_DIM"),{}, {})


def test_device_reference_requires_reviewed_package_and_lands():
    fp=dict(reference="X1",value="LTR390",library_id="lib:LTR390",pads=[dict(type="smd")]*6)
    assert not connector(fp,{}, {})
    assert connector(fp,{}, {"X1":{"include":True}})
    assert connector(dict(fp,pads=fp["pads"][:-1]),{}, {})
    assert connector(dict(fp,library_id="lib:U.FL"),{}, {})
    assert connector(dict(fp,pads=[dict(type="thru_hole")]*6),{}, {})


def test_micro_usb_ground_supports_must_match_complete_pattern():
    from boards.cad.connectors.working import _retaining_tabs
    contacts={"D+","D-","ID","VBUS","GND"}
    supports={f"SPRT@{i}" for i in range(1,5)}
    bases={"BASE@1","BASE@2"}
    pads=[dict(number=n,net="0V" if n in supports|bases|{"GND"} else n,
               type="thru_hole" if n in supports else "smd") for n in contacts|supports|bases]
    fp=dict(library_id="lib:4UCONN_20329_SLIM",pads=pads)
    assert _retaining_tabs(fp)==supports|bases
    hole=dict(number="",type="np_thru_hole",net=None)
    assert _retaining_tabs(dict(fp,pads=pads+[hole,hole]))==supports|bases
    assert not _retaining_tabs(dict(fp,pads=pads+[dict(hole,type="smd")]))
    assert not _retaining_tabs(dict(fp,pads=pads[:-1]))
    assert not _retaining_tabs(dict(fp,library_id="lib:UNKNOWN"))
    next(p for p in pads if p["number"]=="BASE@1")["net"]="SHIELD"
    assert not _retaining_tabs(fp)


@pytest.mark.parametrize("package,kind,contacts,tabs",[
    ("USB_A-UGO4DD","thru_hole",["GND","D+","D-","VBUS"],["MNT1","MNT2"]),
    ("JST-2-SMD","smd",["1","2"],["NC1","NC2"]),
    ("1X04_1MM_RA","smd",["1","2","3","4"],["NC1","NC2"]),
])
def test_unwired_lugs_preserve_numbered_contacts_and_wired_variants(package,kind,contacts,tabs):
    from boards.cad.connectors.working import pin_rows
    pads=[dict(number=n,type=kind,net=None,position=dict(x=1,y=2)) for n in contacts+tabs]
    fp=dict(reference="X1",library_id="lib:"+package,side="front",pads=pads)
    def numbers(overrides=None):
        return [r["pin"] for r in pin_rows(fp,overrides or {})]
    assert numbers()==contacts
    assert numbers({"X1":{"pins":{tabs[0]:{"name":"Tab"}}}})==contacts+tabs[:1]
    pads.append(dict(number="",type="np_thru_hole",net=None))
    assert numbers()==contacts
    pads[0]["type"]="unknown"
    assert numbers()==contacts+tabs
    pads[0]["type"]=kind
    pads[-2]["net"]="GND"
    assert numbers()==contacts+tabs


def test_mating_contacts_preserve_unknowns_and_numbered_unconnected_pads():
    from boards.cad.connectors.working import pin_rows
    def pad(n):
        return dict(number=n,type="smd",net="GND" if n.startswith("MT") else None,
                    position=dict(x=1,y=2))
    fp=dict(reference="J1",library_id="lib:JST_SH4",side="front",
            pads=[pad(n) for n in ("1","2","3","4","MT1","MT2")])
    assert [p["pin"] for p in pin_rows(fp,{})]==["1","2","3","4"]
    assert len(list(pin_rows(fp,{"J1":{"pins":{"MT1":{"name":"Shell"}}}})))==5
    assert len(list(pin_rows(dict(fp,library_id="lib:UNKNOWN"),{})))==6
    assert len(list(pin_rows(dict(fp,pads=fp["pads"][1:]),{})))==5
    fp["pads"][-1]["type"]="thru_hole"
    assert len(list(pin_rows(fp,{})))==6


def test_overhanging_lcd_drills_preserve_edge_slots():
    from boards.cad.working import _outside_board
    lcd = dict(x=7.4, y=63.006, drill_x=2, drill_y=2)
    assert _outside_board(lcd, 50.8, 60.96)
    assert not _outside_board(dict(lcd, y=33.006), 50.8, 60.96)
    assert not _outside_board(dict(lcd, y=61.965), 50.8, 60.96)
    assert not _outside_board(dict(lcd, drill_x=5), 50.8, 60.96)
    assert _outside_board(dict(lcd, x=-1.1, y=30), 50.8, 60.96)


def test_tied_pads_require_board_specific_evidence():
    pcb = dict(reference="JP1",library_id="lib:1X05",value="",pads=[dict(net="N1")]*5)
    components = [dict(reference=ref,pcb=dict(pcb,reference=ref)) for ref in ("JP1","JP2")]
    group = dict(footprint="lib:1X05",references=["JP1"],common_net=True,reason="Prototyping strip")
    reviewed = reviewed_features([group],components)
    assert set(reviewed)=={"JP1"}
    assert reviewed["JP1"]["status"]=="not_applicable"
    assert not connector(pcb,reviewed["JP1"],{})
    assert connector(pcb,reviewed["JP1"],{"JP1":{"include":True}})
    assert connector(pcb,{}, {})
    for bad in (dict(group,footprint="lib:1X06"),dict(group,references=["bad"]),
                dict(group,reason=""),dict(group,references=["JP1","JP1"])):
        with pytest.raises(ValueError):
            reviewed_features([bad],components)
    for options in (dict(blocked={"JP1":"verify"}),dict(overrides={"JP1":"part"})):
        with pytest.raises(ValueError):
            reviewed_features([group],components,**options)
    for net in ("N2",""):
        components[0]["pcb"]["pads"]=[dict(net=net),dict(net="N1")]
        with pytest.raises(ValueError):
            reviewed_features([group],components)

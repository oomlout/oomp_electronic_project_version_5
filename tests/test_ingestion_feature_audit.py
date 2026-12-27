from boards.ingestion.audit.features.working import differences


def test_recheck_detects_purchased_clip_even_when_the_current_csv_matches_cad():
    pad=dict(number="P$1",type="thru_hole",net="CAPTOUCH1",drill=dict(diameter=3.2))
    fp=dict(reference="TP30",value="SEWTAPPCB_ALLIGATOR",library_id="lib:PCB_ALLI",pads=[pad])
    components=[dict(reference="TP30",pcb=fp)]
    row=dict(reference="TP30",pin="P$1",net="CAPTOUCH1")
    issues=differences(components,{},[row],[],{})
    assert len(issues)==2 and "in BOM" in issues[0] and "missing" in issues[1]
    for pins in ([dict(row,net="CAPTOUCH2")],[row,row]):
        assert len(differences(components,{},[],pins,{}))==1
    assert not differences(components,{},[],[row],{})
    assert not differences(components,{},[],[],{"TP30":{"include":False}})


def test_recheck_distinguishes_solder_links_from_a_pogo_header():
    pads=[dict(number=str(n),type="smd",size=dict(x=.635,y=1.27)) for n in [1,2]]
    fp=dict(value="Ant Sel",library_id="lib:SMT-JUMPER_2_NO_NO-SILK",pads=pads)
    header=dict(value="ISP",library_id="lib:2X3_POGO",pads=[
        dict(type="thru_hole",number=f"P${n}") for n in range(1,7)])
    parts=[dict(reference="JP1",pcb=fp),dict(reference="J1",pcb=header)]
    issues=differences(parts,{},parts,[],{})
    assert len(issues)==1 and issues[0].startswith("JP1 in BOM")
    assert not differences(parts,{},parts[1:],[],{})


def test_recheck_uses_each_surface_land_even_on_a_mixed_header():
    pads = [dict(number=str(n)+suffix,type=kind,layers=[layer],net=str(n))
            for suffix,kind,layer in (("","thru_hole","*.Cu"),("'","smd","B.Cu"))
            for n in range(1,7)]
    fp = dict(reference="RPI1",side="front",value="",library_id="RASPBERRYPI_2X3_THMSMT",pads=pads)
    parts = [dict(reference="RPI1",pcb=fp)]
    rows = [dict(reference="RPI1",pin=p["number"],net=p["net"],
                 side="back" if p["type"]=="smd" else "front") for p in pads]
    assert not differences(parts,{},[],rows,{})
    assert len(differences(parts,{},[],rows[:6],{}))==6
    rows[-1]["side"]="front"
    assert differences(parts,{},[],rows,{})==["RPI1.6' needs back surface contact on 6"]

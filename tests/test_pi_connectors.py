import pytest
from boards.cad.connectors.pi.working import layout, pad_side
from boards.cad.connectors.working import connector, pin_rows


def bonnet():
    pads = [dict(number=prefix+str(n), type=kind, net="N"+str(n), layers=layers)
            for prefix,kind,layers in [("","thru_hole",["*.Cu"]),("S","smd",["B.Cu","B.Mask"])]
            for n in range(1,41)]
    pads += [dict(number=str(n), type="smd", net=None, shape="roundrect",
                  layers=["B.Cu","B.Mask"], size=dict(x=1,y=1)) for n in (41,42)]
    pads.append(dict(number="", type="np_thru_hole"))
    return dict(library_id="working-import-fps:PI_BONNET_THMSMT", pads=pads, side="front")


def test_bonnet_has_two_distinct_lands_for_each_contact():
    fp = bonnet()
    assert layout(fp) == {"41","42"}
    assert pad_side(fp, fp["pads"][0]) == "front"
    assert pad_side(fp, fp["pads"][40]) == "back"
    assert pad_side({"side":"back"}, {"type":"smd","layers":["F.Cu","F.Mask"]}) == "front"
    assert pad_side({"side":"back"}, {"type":"smd"}) == "back"


def test_guide_includes_header_and_omits_only_the_marks():
    fp = dict(bonnet(), reference="RPI1", value="")
    for i, pad in enumerate(fp["pads"]):
        pad["position"] = dict(x=i, y=0)
    assert connector(fp, {}, {})
    assert not connector(fp, {}, {"RPI1":{"include":False}})
    rows = list(pin_rows(fp, {}))
    assert len(rows)==80
    assert rows[0]["pin"]=="1" and rows[0]["side"]=="front"
    assert rows[40]["pin"]=="S1" and rows[40]["side"]=="back"
    manual = {"RPI1":{"pins":{"41":{"name":"Reviewed"}}}}
    assert list(pin_rows(fp,manual))[-1]["name"]=="Reviewed"


@pytest.mark.parametrize("index,update", [
    (80, {"net":"wired"}), (81, {"layers":["B.Cu","B.Mask","B.Paste"]}),
    (81, {"size":dict(x=1,y=2)}), (80, {"type":"thru_hole"}), (0, {"net":"different"}),
    (1, {"number":"1"}), (2, {"number":"unknown"}), (82, {"net":"GND"})])
def test_unexpected_variant_needs_separate_review(index, update):
    fp = bonnet()
    fp["pads"][index].update(update)
    assert layout(fp) is None


def test_cowbell_requires_all_four_lands_per_position():
    pads = [dict(number=p+str(i), type=t, net=str((i+1)//2))
            for p,t in (("S","smd"),("T","thru_hole")) for i in range(1,81)]
    fp = dict(library_id="PICOWBELL_DUALSMTTHM", pads=pads)
    assert layout(fp) == set()
    pads[0]["net"] = "different"
    assert layout(fp) is None


def test_short_header_can_have_unused_contacts():
    pads = [dict(number=str(i)+suffix, type=t, net=None if i==1 else str(i))
            for suffix,t in (("","thru_hole"),("'","smd")) for i in range(1,7)]
    fp = dict(library_id="RASPBERRYPI_2X3_THMSMT", pads=pads)
    assert layout(fp) == set()
    pads.pop()
    assert layout(fp) is None

"""Resolve explicitly reviewed PCB features without classifying unrelated headers."""
from collections import Counter
import re


_SEWING_CONTACTS = {
    "PETAL-SMALL-2SIDE": ("SEWTAP6", "1", 2.2),
    "SEWINGTAP_0.5": ("SEWTAP0.5IN", "TAP", 1.2),
    "SEWINGTAP_2.0": ("SEWTAP-2.0IN", "P$1", 1.5),
    "SEWALLI": ("SEWTAP-ALLIGATOR", "P$1", 3.2),
    "PCB_ALLI": ("SEWTAPPCB_ALLIGATOR", "P$1", 3.2),
    "PCB_ALLI_LONG": ("SEWTAP_ALLILONG", "P$1", 3.2),
}


def sew_contact(footprint):
    """Match a single plated sewing contact, allowing KiCad's numeric suffix."""
    package = footprint.get("library_id","").rsplit(":",1)[-1].upper()
    spec = _SEWING_CONTACTS.get(re.sub(r"_\d+$","",package))
    pads = footprint.get("pads") or []
    if not spec or len(pads)!=1 or pads[0].get("type")!="thru_hole":
        return False
    return spec == (str(footprint.get("value","")).upper(), pads[0].get("number"),
                    (pads[0].get("drill") or {}).get("diameter"))


def single_contact_reason(reference, footprint):
    """Recognize single-land Eagle probe footprints by name and physical dimensions."""
    package = footprint.get("library_id","").rsplit(":",1)[-1].upper()
    pads = footprint.get("pads") or []
    if len(pads)!=1:
        return None
    pad = pads[0]
    size = pad.get("size") or {}
    shape = (pad.get("type"),pad.get("number"),size.get("x"),size.get("y"))
    value = footprint.get("value","")
    if (package=="PAD-0.008" and value=="PAD" and shape==("smd","P$1",.2032,.2032)):
        return "Single copper land formed on the board."
    if not re.fullmatch(r"TP\d+", str(reference), re.I):
        return None
    if (package=="P1-13" and value=="TPPAD1-13" and shape==("thru_hole","TP",2.159,2.159)
            and (pad.get("drill") or {}).get("diameter")==1.3208):
        return "Plated test contact formed on the board."
    if (package=="TP15R" and value=="PTR1TP15R" and shape==("smd","TP",1.5,1.5)
            or package=="TESTPOINT_RECT_1X3MM" and shape==("smd","P$1",3.,1.5)
            or package in {"TESTPOINT_MINUS_1X3MM","TESTPOINT_PLUS_1X3MM"} and shape==("smd","P$1",.5,.5)):
        return "Exposed copper test pad."
    return None


_PROBE_LANDS = {
    # Actual copper dimensions in mm. Some imported values name a different size.
    "TESTPOINT-0.75MM": ("1", 0.75, 0.75),
    "TP_SMD_0.75MM": ("1", 0.75, 0.75),
    "TP-D35MIL": ("1", 0.889, 0.889),
    "TESTPOINT-1.0MM": ("1", 1.016, 1.016),
    "TESTPOINT-1.25MM": ("1", 1.25, 1.25),
    "B1,27": ("TP", 1.27, 1.27),
    "TP-1P0": ("TP", 1.0, 1.0),
    "TP15R": ("TP", 1.5, 1.5),
    "TP16R": ("TP", 1.6, 1.6),
    "PAD-1.5X2.0": ("P$1", 1.5, 2.0),
    "PAD.03X.03": ("P$1", 0.762, 0.762),
    "PAD.03X.04": ("P$1", 1.016, 1.016),
    "1P-35MIL": ("P$1", 0.889, 0.889),
    "TESTPOINT_RECT_1X3MM": ("P$1", 3.0, 1.5),
    "TESTPOINT_PLUS_1X3MM": ("P$1", 0.5, 0.5),
    "TESTPOINT_MINUS_1X3MM": ("P$1", 0.5, 0.5),
}


def fabricated_contact_reason(fields, pcb):
    """Only known copper patterns qualify. TESTPOINT_SMT also fits a purchased contact."""
    name = pcb.get("library_id", "").rsplit(":", 1)[-1].upper()
    pads = pcb.get("pads") or []
    if (
        not pads
        or fields.get("mpn")
        or fields.get("manufacturer")
        or pcb.get("is_mounting_hole")
    ):
        return None
    numbers = {str(p.get("number", "")) for p in pads}

    def size(p):
        dims = p.get("size") or {}
        return dims.get("x"), dims.get("y")

    def smd(p):
        return p.get("type") == "smd" and not (p.get("drill") or {}).get("diameter")

    # Watterott Eagle solder jumpers can be named LED+ or LED-. The
    # designator says what they select and does not identify an LED.
    jumper = re.fullmatch(r"JUMPER([23])(?:-(0201|0402|0603))?(?:_NC)?",name)
    if (jumper and pcb.get("value")==name.replace("_","-")
            and fields.get("library_id","").rsplit(":",1)[-1] == pcb["value"]
            and len(pads)==int(jumper[1]) and all(smd(pad) for pad in pads)):
        styles = {
            (2,"0201"): [(0.4,0.4,-0.3),(0.4,0.4,0.3)],
            (2,"0402"): [(0.8,0.9,-0.55),(0.8,0.9,0.55)],
            (3,"0402"): [(0.8,0.9,-1.1),(0.8,0.9,0.0),(0.8,0.9,1.1)],
            (2,"0603"): [(1.25,1.25,-0.76),(1.25,1.25,0.76)],
            (3,"0603"): [(1.25,1.25,-1.4),(1.0,1.25,0.0),(1.25,1.25,1.4)],
        }
        expected=styles.get((len(pads),jumper[2] or "0603"))
        if expected and all('B.Cu' in (p.get('layers') or []) and
                            'F.Cu' not in (p.get('layers') or []) for p in pads):
            # KiCad mirrors local Y for an Eagle jumper on the underside.
            expected = [(w,h,-y) for w,h,y in expected]
        observed={pad.get("number"):(*size(pad),(pad.get("local_position") or {}).get("y"))
                  for pad in pads}
        if (expected and observed=={str(i):point for i,point in enumerate(expected,1)}
                and all((p.get("local_position") or {}).get("x")==0 for p in pads)):
            return "Eagle solder jumper on the PCB. The marked circuit name is not a purchased device."

    # Watterott's PASSER is a pinless optical registration mark, not a crystal.
    if (len(pads)==1 and (name,pcb.get("value")) in {
            ("PASSER_07MM","PASSER-07"), ("PASSER","PASSER")}
            and re.fullmatch(r"X[0-9]+",pcb.get("reference") or "")
            and numbers=={"X"} and smd(pads[0])
            and (size(pads[0])==(.7,.7) or name=="PASSER" and size(pads[0])==(.762,.762))
            and pads[0].get("shape") in {"roundrect","circle"}
            and "net" in pads[0] and not pads[0]["net"]
            and set(pads[0].get("layers") or ()) in ({"F.Cu"},{"F.Cu","F.Mask"},{"B.Cu"},{"B.Cu","B.Mask"})):
        return f"Unconnected {size(pads[0])[0]} mm Eagle registration mark. No component is fitted."

    def bare(p):
        layers = set(p.get("layers") or [])
        return (
            smd(p)
            and bool(layers & {"F.Cu", "B.Cu"})
            and not any(layer.endswith(".Paste") for layer in layers)
        )

    def lands(labels, dims):
        return (
            len(pads) == len(labels)
            and numbers == set(labels)
            and all(smd(p) and size(p) == dims for p in pads)
        )

    if len(pads) == 1:
        p = pads[0]
        if name in _PROBE_LANDS and bare(p):
            expected = _PROBE_LANDS[name]
            if (str(p.get("number")), *size(p)) == expected and any(
                layer.endswith(".Mask") for layer in p["layers"]
            ):
                return "Exposed probe land with no solder paste, formed on the PCB."
        if p.get("type") == "thru_hole":
            package = re.sub(r"_\d+$", "", name)
            drill = (p.get("drill") or {}).get("diameter")
            sewing = {
                "PETAL-SMALL-2SIDE": (3.216, 2.2),
                "PETAL-MEDIUM-2SIDE": (3.81, 2.794),
                "PETAL-LONG-1-2SIDE": (4.064, 2.794),
                "PAD-LONG-2-SIDED": (4.064, 2.794),
            }
            if package in sewing and numbers == {"1"}:
                width, diameter = sewing[package]
                if size(p) == (width, width) and drill == diameter:
                    return "Plated sewing or wire contact formed in the board."
            if (
                name == "CAPSENSE_BUTTON_PADS_ONLY"
                and numbers == {"CAPSENSE_PAD"}
                and size(p) == (0.8636, 0.8636)
                and drill == 0.508
            ):
                return "Capacitive sensing electrode formed in the PCB."

    if all(bare(p) for p in pads):
        probe_sets = {"PAD_05_03X2_TP": "123456", "PAD_05_03X2_TP_NO4": "12356"}
        if name in probe_sets and lands(probe_sets[name], (1.27, 1.27)):
            return "Programming fixture contact pads formed in the PCB."
        if name == "TEST_3.08_4P" and lands("1234", (1.2, 1.2)):
            return "Four exposed programming test pads."
        if name == "SOLDER_PAD_2" and lands(["P$1", "P$2"], (1.016, 2.54)):
            return "Two wire solder lands formed on the PCB."
        if name in {"2PT_GND_TIE", "2PT_GND_TIE_SMALL"} and lands(
            ["P$1", "P$2"], (0.5, 0.5) if name.endswith("_SMALL") else (1.27, 0.635)
        ):
            return "Copper net tie formed on the PCB."
        touch = {
            "CAPTOUCH_6X9MM_GOLD": (9.0, 6.0),
            "CAPTOUCH_6X9MM": (9.0, 6.0),
            "CAPTOUCH_7X9MM": (9.0, 7.0),
        }
        if (name in touch and lands(["P$1"], touch[name])) or (
            name == "CAPTOUCH_5SLIDER"
            and lands([f"P${i}" for i in range(1, 6)], (1.27, 1.27))
        ):
            return "Capacitive touch electrodes formed in the PCB."

    jumper = re.fullmatch(
        r"SMT-JUMPER_([23])_(?:(?:[12]-)?NC_PASTE|NO)_(?:NO-)?SILK", name
    )
    if jumper or name in {
        "PAD-HUMPER-3-1&2_NC_BY_PASTE_YES_SILK_FULL_BOX",
        "PAD-JUMPER-3-NO-TIGHT",
    }:
        if lands("12" if jumper and jumper[1] == "2" else "123", (0.635, 1.27)):
            return "Solder jumper lands formed in the PCB."
    if (
        (name == "SJ_ROUND" and lands("12", (0.3048, 0.1524)))
        or (name == "JUMPER-ROUND-NC" and lands(["P$1", "P$2"], (0.2, 0.2)))
        or (name == "JUMPER-ROUND-3-NO-R" and lands(["P$1", "P$2", "P$3"], (0.2, 0.2)))
        or (
            name == "SJ-SHORT"
            and len(pads) == 3
            and numbers == {"1", "2", "S"}
            and all(
                smd(p)
                and size(p)
                == ((0.1524, 0.508) if p["number"] == "S" else (1.016, 0.254))
                for p in pads
            )
        )
    ):
        return "Solder jumper formed in copper."
    bite = re.fullmatch(r"MOUSE-BITE-([2346])", name)
    if bite:
        count = int(bite[1])
        holes = [
            p
            for p in pads
            if p.get("type") == "np_thru_hole"
            and not p.get("net")
            and (p.get("drill") or {}).get("diameter") == 0.381
        ]
        traces = [p for p in pads if bare(p) and size(p) == (0.508, 0.2032)]
        if (
            len(holes) == count + 1
            and len(traces) == count
            and len(pads) == 2 * count + 1
        ):
            return "Panel breakaway perforations and copper traces."
    return None


def reviewed_features(groups, components, overrides=None, blocked=None):
    if not groups:
        return {}
    if not isinstance(groups,list):
        raise ValueError("project_board_features must be a list")
    counts = Counter(c["reference"] for c in components if c.get("pcb"))
    footprints = {c["reference"]:c["pcb"] for c in components if c.get("pcb")}
    reviewed = {}
    for group in groups:
        refs = group.get("references")
        reason = group.get("reason")
        package = group.get("footprint")
        if (not isinstance(refs,list) or not refs or not isinstance(reason,str)
                or not reason.strip() or not package):
            raise ValueError("A board feature requires references, a footprint and a reason")
        for ref in refs:
            if counts[ref]!=1 or ref in reviewed or ref in (overrides or {}) or ref in (blocked or {}):
                raise ValueError(f"Unknown, duplicate or conflicting board feature {ref}")
            fp = footprints[ref]
            if fp.get("library_id")!=package:
                raise ValueError(f"Board feature {ref} has a different footprint")
            if group.get("common_net"):
                nets = {p.get("net") for p in fp.get("pads",[])}
                if len(nets)!=1 or not all(nets):
                    raise ValueError(f"Board feature {ref} must have a single named net")
            reviewed[ref] = dict(status="not_applicable", board_feature=True, accepted=False,
                                 oomp_id=None, proposed_oomp_id=None, confidence=0.0,
                                 inferred={}, reasons=[reason], candidates=[])
    return reviewed

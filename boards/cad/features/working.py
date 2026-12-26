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

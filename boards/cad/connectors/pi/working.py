"""Recognize verified Pi and Pico host footprints without guessing from references."""

# Expected footprint structure, excluding separate non-plated holes.
_SINGLE = {
    "RASPBERRYPIV2_SHIELD": 26, "PI_BONNET_SMT_NODIM": 40,
    "PI_BONNET_NODIM": 40, "PI_BONNET": 40, "PI_HAT_NOSLOTS": 40,
    "PI_HAT_SLOTS": 40, "PI_HAT_SMT_SLOTS": 40, "RASPBERRYPI_BPLUS_SHIELD_SMT": 40,
    "RASPBERRY_PI_SHIELD_BOTTOM_ENTRY_NOHOLES": 40, "PICOWBELL_THM": 40, "PICOWBELL": 40,
}
_PAIRED = {"RASPBERRYPI_2X3_THMSMTTOP": 6, "RASPBERRYPI_2X3_THMSMT": 6,
           "RASPBERRYPI_2X5_THMSMT": 10}
_HEADER = {"RASPI_2X20_THMSMT", "RASPI_2X20_THMSMT_TOP"}
_MARKED = {"PI_BONNET_THMSMT", "PI_HAT_SMTTHM_SLOTS", "PI_BONNET_SMT"}
_KNOWN = set(_SINGLE) | set(_PAIRED) | _HEADER | _MARKED | {"PICOWBELL_DUALSMTTHM"}


def layout(fp):
    """Return non-contact marks for a known layout, or None for an unfamiliar variant."""
    package = fp.get("library_id", "").rsplit(":", 1)[-1].upper()
    if package not in _KNOWN:
        return None
    lands = [p for p in fp.get("pads", []) if p.get("type") != "np_thru_hole"
             or p.get("number") or p.get("net")]
    pads = {p.get("number"): p for p in lands}
    if len(pads) != len(lands) or any(p.get("type") not in {"thru_hole", "smd"} for p in lands):
        return None
    count = _SINGLE.get(package, _PAIRED.get(package, 40))
    numbers = {str(i) for i in range(1, count + 1)}
    marks = {"41", "42"} if package in _MARKED else set()
    for mark in marks:
        pad = pads.get(mark, {})
        size = pad.get("size") or {}
        if (pad.get("net") or pad.get("type") != "smd" or size.get("x") != 1 or size.get("y") != 1
                or pad.get("shape") not in {"circle","roundrect"}
                or set(pad.get("layers", [])) not in ({"B.Cu", "B.Mask"}, {"F.Cu", "F.Mask"})):
            return None
    if package == "PICOWBELL_DUALSMTTHM":
        groups = [[prefix + str(n) for prefix in "ST" for n in (2*i-1, 2*i)] for i in range(1, 41)]
    elif package in _PAIRED:
        groups = [[n, n + "'"] for n in numbers]
    elif package in _HEADER or package in _MARKED - {"PI_BONNET_SMT"}:
        groups = [[n, "S" + n] for n in numbers]
    else:
        groups = [[n] for n in numbers]
    if {n for group in groups for n in group} | marks != set(pads):
        return None
    for group in groups:
        if len({pads[n].get("net") for n in group}) != 1:
            return None
    return marks


def pad_side(fp, pad):
    """An SMD land may sit on the face opposite its parent footprint."""
    if pad.get("type") == "smd":
        copper = set(pad.get("layers") or ()) & {"F.Cu", "B.Cu"}
        if copper == {"B.Cu"}:
            return "back"
        if copper == {"F.Cu"}:
            return "front"
    return fp["side"]

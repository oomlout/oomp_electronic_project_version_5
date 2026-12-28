"""Package-specific aliases for the electronic component intake.

Never infer an order number from a family name. Exact orders, generic families
and review candidates carry distinct evidence through the normal match report.
"""

from .variants import working as variants
import csv
import hashlib
from pathlib import Path
from collections import defaultdict

RULES = Path(__file__).with_name("intake.csv")
FEATURE_RULES = Path(__file__).resolve().parents[1] / "cad" / "features" / "working.py"


def rule_hash(parts):
    return hashlib.sha256(
        Path(__file__).read_bytes()
        + b"\0"
        + RULES.read_bytes()
        # Automatic copper features also apply to boards without authored overrides.
        + b"\0"
        + FEATURE_RULES.read_bytes()
        + variants.fingerprint(parts)
    ).hexdigest()


def rules():
    with RULES.open(encoding="utf-8-sig", newline="") as stream:
        yield from csv.DictReader(stream)


def text(value):
    return str(value or "").strip().upper()


def tail(value):
    return text(value).split(":")[-1]


def identity(metadata, directory):
    supplier = text(metadata.get("part_number_jlcpcb"))
    if not supplier:
        codes = {
            text(d.get("part_number"))
            for d in metadata.get("distributors") or []
            if text(d.get("key")) == "LCSC" and d.get("part_number")
        }
        if len(codes) == 1:
            supplier = codes.pop()
    return dict(
        order=text(metadata.get("part_number_manufacturer")),
        supplier=supplier,
        manufacturer=text(metadata.get("manufacturer")),
        pins=len(metadata.get("pins") or []),
        drawing_verified=variants.verified(directory),
    )


def prepare(identities):
    result = defaultdict(list)
    for row in rules():
        info = identities.get(row["oomp_id"])
        if not info:
            continue
        values = set(row["values"].split("|"))
        if info["order"]:
            values.add(info["order"])
        for fp in row["footprints"].split("|"):
            result[fp].append((row, info, values))
    return dict(result)


def review_reason(row, info, pcb, unit, exact):
    family = row["family"]
    fp = tail(pcb.get("library_id"))
    pads = [pad for pad in pcb.get("pads", []) if pad.get("number")]
    numbers = {str(pad["number"]) for pad in pads}
    if fp in {
        "SOD-123FL",
        "SOD-323F",
        "SOD-323_MINI",
        "BTN_KMR2_SLIM",
        "EVQ-Q2_SMALLER",
        "4UCONN_20329_SLIM",
        "4UCONN_20329_NARROW",
    }:
        return "Check the alternative land pattern before assigning this package."
    if family.startswith("MIC5225-"):
        pins = {
            str(pin["number"]): text(pin.get("name")) for pin in unit.get("pins", [])
        }
        if (
            numbers != set("12345")
            or pins.get("1") not in {"IN", "VIN"}
            or pins.get("2") != "GND"
            or pins.get("3") not in {"EN", "ENABLE"}
            or pins.get("5") not in {"OUT", "VOUT"}
            or any(p.get("net") for p in pads if str(p["number"]) == "4")
        ):
            return "Verify fixed MIC5225 pinout and NC pin 4. Check for a connected LP298X bypass."
    if family == "10 uF 16 V 10% tantalum EIA 3216" and not exact:
        symbol = tail(unit.get("library_id"))
        if symbol not in {"10UF-POLAR-EIA3216-16V-10%(TANT)", "10UF-16V-10%(TANT)"}:
            return (
                "Need 16 V, 10% and tantalum evidence beyond case size and capacitance."
            )
    # Some imports name mounting tabs as electrical pads, or merge the two
    # sides of a reversible connector. Accept only the observed contact sets.
    if family == "C165948":
        signals = set("A1B12 A4B9 A5 A6 A7 A8 B1A12 B4A9 B5 B6 B7 B8".split())
        if (
            not exact
            or info["pins"] != 16
            or numbers != signals | {"M1", "M2", "M3", "M4"}
            or any(p["type"] != "smd" for p in pads if p["number"] in signals)
        ):
            return "Confirm the C165948 supplier code and shield contacts."
        return ""
    if family == "SSSS811101" and numbers == set("A B C SUP1 SUP2 SUP3 SUP4".split()):
        pads = [pad for pad in pads if not pad["number"].startswith("SUP")]
    if family == "DF40C-70DP-0.4(51)" and numbers == {str(i) for i in range(1, 71)} | {
        "NC1",
        "NC2",
        "NC3",
        "NC4",
    }:
        if any(p.get("net") for p in pads if p["number"].startswith("NC")):
            return "Verify the extra DF40C contacts."
        pads = [pad for pad in pads if not pad["number"].startswith("NC")]
    numbers = {str(pad["number"]) for pad in pads}
    if row["review"] and not exact:
        return row["review"]
    if len(numbers) != info["pins"] or not numbers:
        return "Numbered PCB contacts differ from catalogue pins. Check tabs and exposed pads."
    mount = "thru_hole" if "_dip_" in row["oomp_id"] else "smd"
    if any(p.get("type") != mount for p in pads):
        return "Check mounting type against the package."
    return ""


def resolve(intake, fields, pcb, unit, connectivity=None, units=None):
    fp = tail(fields["footprint"])
    options = intake.get(fp)
    board_fp = tail(pcb.get("library_id"))
    if not options or board_fp not in {fp, fp + "_1"}:
        return
    value = text(fields["value"]) or "<BLANK>"
    mpn = text(fields["mpn"])
    maker = text(fields["manufacturer"])
    props = unit.get("properties") or {}
    suppliers = {
        text(props.get(k))
        for k in (
            "LCSC",
            "LCSC Part #",
            "LCSC Part",
            "LCSC Part Number",
            "JLCPCB Part #",
        )
    } - {""}
    symbol = tail(fields["library_id"])
    found = []
    reviews = {}
    for row, info, values in options:
        family = row["family"]
        if board_fp != fp and board_fp not in row["footprints"].split("|"):
            continue
        if value not in values and not (
            mpn and mpn == info["order"] and value == "<BLANK>"
        ):
            continue
        if mpn and mpn != info["order"] and not (family == "FT232RL" and mpn == family):
            continue
        if maker and maker != info["manufacturer"]:
            continue
        if suppliers and suppliers != {info["supplier"]}:
            continue
        if family == "74HC4050" and (
            ("TSSOP" in symbol and fp != "TSSOP16")
            or ("PWR" in value and "nexperia" in row["oomp_id"])
        ):
            found.append(
                (row["oomp_id"], False, "Check the package and manufacturer suffix.")
            )
            continue
        if (
            family in {"MBRA140", "B340A", "PMEG4005EJ", "DMG2307L"}
            and value not in {family, info["order"]}
            and family not in symbol
        ):
            continue
        if family in {"BME280", "BMP280", "BMP384", "BMP581"} and any(
            model in symbol and model != family
            for model in ("BME280", "BMP280", "BME680", "BMP384", "BMP581")
        ):
            continue
        exact = bool(info["order"] and info["order"] in {mpn, value} or suppliers)
        if (
            family in variants.POLICY
            and row["oomp_id"] == variants.POLICY[family]["oomp_id"]
            and (
                family not in variants.PACKAGES
                or board_fp in variants.PACKAGES[family]["footprints"]
            )
        ):
            evidence_unit = variants.evidence_unit(family, unit, units)
            review = variants.assess(
                family, info, pcb, evidence_unit, connectivity or {}
            )
            if review.get("footprint") == "probable":
                exact = False
            reviews[row["oomp_id"]] = review
            reason = "" if review["decision"] == "family" else review["reason"]
        else:
            reason = review_reason(row, info, pcb, unit, exact)
        found.append((row["oomp_id"], exact, reason))
    if not found:
        return
    if len(found) != 1:
        return dict(
            status="ambiguous",
            reasons=["Multiple catalogue intake rules agree."],
            candidates=[
                dict(oomp_id=k, score=0.9, reasons=["Matching value and footprint."])
                for k, _, _ in found
            ],
        )
    identifier, exact, reason = found[0]
    review = reviews.get(identifier)
    extra = {"variant_review": review} if review else {}
    if reason:
        return dict(
            **extra,
            status="unmatched",
            proposed_oomp_id=identifier,
            reasons=[reason],
            candidates=[dict(oomp_id=identifier, score=0.9, reasons=[reason])],
        )
    evidence = (
        "Catalogue order code or supplier number, footprint and pad count agree."
        if exact
        else "Family, package and contact count agree. The catalogue order is representative only."
    )
    if review:
        review["order_confirmed"] = exact
        if not exact:
            evidence = review["reason"]
    return dict(
        **extra,
        status="matched",
        accepted=True,
        oomp_id=identifier,
        proposed_oomp_id=identifier,
        identity_scope="exact_order" if exact else "generic_family",
        confidence=1.0 if exact else 0.95,
        reasons=[evidence],
    )

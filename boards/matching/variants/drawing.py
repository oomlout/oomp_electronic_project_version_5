"""Draw measured copper, reference outlines and actual terminal connectivity."""

from functools import lru_cache
from io import BytesIO

from PIL import Image, ImageDraw, ImageFont

INK = "#18243b"
BLUE = "#2056ed"
TEAL = "#008773"
RED = "#cb314b"
ORANGE = "#b15a00"
MUTED = "#485d75"
PAPER = "#f3f6fb"
GOLD = "#ffb000"
PALETTE = [BLUE, TEAL, "#9439bb", "#d55419", "#367292", "#b02868"]


@lru_cache(None)
def font(size, bold):
    for name in (
        ["segoeuib.ttf", "DejaVuSans-Bold.ttf"]
        if bold
        else ["segoeui.ttf", "DejaVuSans.ttf"]
    ):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    raise RuntimeError("Install Segoe UI or DejaVu Sans")


def label(d, x, y, s, n=19, color=INK, bold=False, anchor="lm", width=None):
    while width and n > 11 and d.textlength(str(s), font(n, bold)) > width:
        n -= 1
    d.text((x, y), str(s), font=font(n, bold), fill=color, anchor=anchor)


def image_bytes(img):
    stream = BytesIO()
    img.save(stream, format="PNG")
    return stream.getvalue()


def plot(d, mid, y, pads, spec, scale):
    sx, sy = spec["span"]
    a, b = spec["pad"]
    slide = spec["form"] == "DPDT"
    cols = [-sx / 2, 0, sx / 2] if slide else [-sx / 2, sx / 2]

    def rect(x, v, w, h):
        return (
            mid + scale * (x - w / 2),
            y + scale * (v - h / 2),
            mid + scale * (x + w / 2),
            y + scale * (v + h / 2),
        )

    for p in pads:
        if p["mount"] == "smd":
            r = rect(p["x"], p["y"], p["w"], p["h"])
            d.rounded_rectangle(
                r, radius=4 if p["shape"] == "roundrect" else 0, fill=BLUE
            )
        elif p["drill"]:
            d.ellipse(rect(p["x"], p["y"], p["w"], p["h"]), fill="#b4c5dd")
            d.ellipse(rect(p["x"], p["y"], p["drill"], p["drill"]), fill=INK)
    for x in cols:
        for v in (-sy / 2, sy / 2):
            d.rectangle(rect(x, v, a, b), outline=GOLD, width=3)
    if slide:
        for x in (-spec["hole_pitch"] / 2, spec["hole_pitch"] / 2):
            d.ellipse(
                rect(x, 0, spec["hole_diameter"], spec["hole_diameter"]),
                outline=GOLD,
                width=3,
            )
    for p in pads:
        if p["pin"]:
            label(
                d,
                mid + p["x"] * scale,
                y + p["y"] * scale,
                p["pin"],
                14,
                "white",
                True,
                "mm",
            )


def dimension(pads):
    lands = [p for p in pads if p["mount"] == "smd"]
    w, h = lands[0]["w"], lands[0]["h"]
    x, y = [max(p[q] for p in lands) - min(p[q] for p in lands) for q in ("x", "y")]
    return f"{w:g} × {h:g} lands    /    {x:g} × {y:g} centres"


def sheet(groups):
    width = 1560
    height = 164 + sum(82 + ((len(rows) + 3) // 4) * 272 for _, _, rows in groups) + 36
    im = Image.new("RGB", (width, height), "white")
    d = ImageDraw.Draw(im)
    label(d, 48, 47, "Switch footprints", 46, INK, True)
    label(
        d,
        48,
        104,
        "Board copper in blue    /    Drawing in amber    /    Dimensions in mm",
        22,
        MUTED,
    )
    label(d, width - 48, 51, "OOMP", 30, BLUE, True, "rm")
    label(
        d,
        width - 48,
        104,
        "Family matches shown as a share of placements",
        20,
        MUTED,
        False,
        "rm",
    )
    y = 140
    for family, spec, rows in groups:
        d.line((48, y, width - 48, y), INK, width=3)
        label(d, 48, y + 35, family, 31, INK, True)
        label(d, 265, y + 36, spec["order"] + "    /    " + spec["form"], 22, MUTED)
        label(
            d,
            width - 48,
            y + 36,
            f"{sum(r['count'] for r in rows)} placements",
            21,
            INK,
            True,
            "rm",
        )
        y += 76
        for i, row in enumerate(rows):
            x = 48 + (i % 4) * 368
            top = y + (i // 4) * 272
            d.rectangle((x, top, x + 355, top + 258), fill=PAPER)
            label(d, x + 16, top + 24, f"{i + 1:02d}", 19, INK, True)
            if spec["form"] == "DPDT":
                hole = next(p for p in row["pads"] if p["drill"])
                label(
                    d,
                    x + 162,
                    top + 24,
                    f"NPTH pad Ø{hole['w']:g}",
                    15,
                    MUTED,
                    False,
                    "mm",
                )
            count = row["count"]
            label(
                d,
                x + 338,
                top + 24,
                f"{row['matched']} / {count}",
                19,
                TEAL if row["matched"] else MUTED,
                True,
                "rm",
            )
            scale = {"KMR2": 48, "AYZ0202": 20, "EVQ-Q2": 27, "RKB2": 42, "EG1390": 20}[
                family
            ]
            plot(d, x + 178, top + 112, row["pads"], spec, scale)
            label(d, x + 178, top + 204, dimension(row["pads"]), 17, INK, True, "mm")
            label(
                d,
                x + 178,
                top + 233,
                row["land"],
                17,
                TEAL if row["land"] in ("nominal", "minimum met") else ORANGE,
                False,
                "mm",
            )
        y += ((len(rows) + 3) // 4) * 272 + 6
    return image_bytes(im)


def diagram(item, spec):
    im = Image.new("RGB", (1160, 510), "white")
    d = ImageDraw.Draw(im)
    pads = item["pads"]
    slide = spec["form"] == "DPDT"
    label(d, 34, 36, item["family"] + "    /    " + item["reference"], 29, INK, True)
    label(
        d,
        1120,
        36,
        item["decision"].upper(),
        24,
        {"family": TEAL, "review": ORANGE, "conflict": RED}[item["decision"]],
        True,
        "rm",
    )
    d.rectangle((32, 75, 563, 412), fill=PAPER)
    plot(d, 298, 246, pads, spec, 43 if slide or item["family"] == "EVQ-Q2" else 82)
    label(d, 298, 440, dimension(pads) + "  mm", 19, INK, True, "mm")
    label(d, 298, 474, "Blue copper    /    Amber drawing", 17, MUTED, False, "mm")
    label(d, 612, 93, "PCB contacts", 22, INK, True)
    label(d, 918, 93, "Schematic nets", 22, INK, True)
    pins = item["pins"]
    nets = {}
    for i, p in enumerate(p for p in pads if p["pin"]):
        y = 146 + i * 42
        col = (
            nets.setdefault(p["net"], PALETTE[len(nets) % len(PALETTE)])
            if p["net"]
            else MUTED
        )
        d.ellipse((612, y - 6, 624, y + 6), fill=col)
        label(d, 642, y, p["pin"], 19, INK, True)
        label(d, 704, y, p["net"] or "open", 18, col, True, width=202)
        value = pins.get(p["pin"], {}).get("net") or "—"
        label(d, 918, y, value, 18, INK, width=210)
    label(
        d,
        612,
        416,
        "O1–P1  +  O2–P2     /     P1–S1  +  P2–S2"
        if item["family"] == "EG1390"
        else "1–2  +  4–5     /     2–3  +  5–6"
        if slide
        else "Each horizontal pair shares a contact",
        19,
        BLUE,
        True,
    )
    label(
        d,
        612,
        448,
        "Two switch positions" if slide else "Normally open pushbutton",
        17,
        MUTED,
    )
    label(d, 612, 480, spec["source"] + "    /    " + spec["order"], 17, MUTED)
    return image_bytes(im)

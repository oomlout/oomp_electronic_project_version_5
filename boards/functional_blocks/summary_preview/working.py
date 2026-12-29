"""Review artwork for projects, pattern populations and example circuits."""

from collections import Counter
import csv, json
import pymupdf
from PIL import Image
from ..circuits.diagram import Drawing, heading, INK, PALETTE
from ..circuits.working import published, load_analysis
from ..examples.working import lookup, ROOT, CAT
from ..squares.working import read_board
from ..squares.readmes import board_section

DEST = ROOT / "report/functional_blocks/circuits"
VIOLET = "#b89aff"
MINT = "#43edc3"
GOLD = "#ffda32"


def pattern_svg(key, name, boards=None):
    if boards is None:
        boards = [c for c in published().values() if "_".join(c["pattern"]) == key]

    def group(g):
        if g["path"][1:3] == ["power_supply","bypass"]:
            return "power_supply_bypass"
        return g["role"]

    counts = Counter(v for b in boards for v in sorted({group(g) for g in b["groups"]}))
    n = len(boards)
    a = Drawing(name, 960, 960)
    heading(a, "PATTERN", name, key)
    a.rect(12, 142, 936, 118, VIOLET)
    a.text(37, 212, f"{n} board" + ("s" if n != 1 else ""), 54, 405, INK)
    a.text(485, 193, "Module frequency" if n > 1 else "Single example", 31, 425, INK)
    a.text(
        485, 230, "Most common groups" if n > 1 else "No comparison yet", 23, 425, INK
    )
    labels = {
        "power_supply_bypass": "Rail bypass",
        "power_supply": "Power circuits",
        "logic": "Digital logic",
        "analog": "Analog",
        "configuration": "Configuration",
        "communication": "Communication",
        "connector": "Connectors",
        "sensor": "Sensors",
        "indicator": "Indicators",
        "level_translation": "Level shifting",
    }
    items = counts.most_common(6)
    if not items:
        a.text(37, 365, "No electrical blocks recorded", 42, 870, "white")
        a.text(37, 428, "See the source examples for evidence and review status.", 25, 870, MINT)
    rows = (len(items) + 1) // 2
    for i, (role, num) in enumerate(items):
        x = 12 + (i % 2) * 472
        h = 681 / rows
        y = 270 + (i // 2) * h
        w = 936 if i == len(items) - 1 and i % 2 == 0 else 464
        color = PALETTE.get(
            role, {"power_supply_bypass": GOLD, "logic": MINT}.get(role, MINT)
        )
        fg = "white" if color == "#294cec" else INK
        a.rect(x, y, w, h - 8, color)
        a.icon(
            x + 22, y + 24, "bypass" if role == "power_supply_bypass" else role, fg, 29
        )
        a.text(x + 70, y + 52, labels.get(role, role.capitalize()), 33, w - 94, fg)
        a.text(x + 22, y + 85, "functional_block_" + role, 17, w - 44, fg, True)
        if n > 1:
            a.text(x + 22, y + h - 66, f"{num / n:.0%}", 49, 180, fg)
            a.text(x + 235, y + h - 68, f"{num} of {n}", 27, 198, fg)
            seg = (w - 44) / 32
            for j in range(32):
                fill = (
                    fg
                    if j < round(num / n * 32)
                    else ("#7195ff" if fg == "white" else "#ffffff")
                )
                a.rect(x + 22 + j * seg, y + h - 45, seg - 3, 17, fill)
        else:
            functions = list(
                dict.fromkeys(
                    g["name"] for g in boards[0]["groups"] if group(g) == role
                )
            )
            for j, v in enumerate(functions[:min(3, int((h-125)/61))]):
                yy = y + 129 + j * 61
                a.rect(x + 19, yy, w - 38, 52, INK)
                a.text(x + 38, yy + 36, v, 28, w - 70, "white")
    return a.finish()


def circuit_svg(d, bid):
    k = d["short"]
    b = next(b for b in d["blocks"] if b["id"] == bid)
    c = published()[k]
    caps = c["support"][bid]
    identity = c["names"][bid]
    address = lookup()[b["part_id"]]
    a = Drawing(identity["name"], 960, 960)
    heading(a, "FUNCTION", identity["name"], address.split("/")[0])
    bg = PALETTE[b["category_path"].split("/")[0]]
    a.rect(12, 142, 936, 503, bg)
    a.text(37, 194, identity["ref"], 33, 200, INK)
    a.text(659, 193, address.split("/")[-1], 25, 265, INK, True)
    a.rect(258, 237, 444, 349, INK)
    a.icon(460, 275, "chip", bg, 40)
    a.text(287, 379, identity["model"], 43, 380)
    a.text(
        287,
        420,
        "IN and EN share VCC" if bid == "B4" else "Analog in · serial out",
        22,
        350,
        bg,
    )
    pins = d["components"][b["primary"]]["pins"]
    for side in (0, 1):
        subset = sorted(
            (
                p
                for p in pins
                if p.get("net")
                and not p["net"].startswith("unconnected-")
                and (p["name"] in {"OUT", "MISO", "SCLK", "CS", "GND"}) == bool(side)
            ),
            key=lambda p: int(p["pin"]),
        )
        for j, p in enumerate(subset):
            y = 411 + (j - (len(subset) - 1) / 2) * 103
            x = 702 if side else 200
            a.rect(x - 4, y - 4, 68, 8, INK)
            a.rect(31 if not side else 752, y - 34, 177, 68, INK)
            a.text(48 if not side else 768, y - 7, p["net"], 23, 144, bg)
            a.text(
                48 if not side else 768, y + 19, p["pin"] + " · " + p["name"], 17, 144
            )
    a.text(287, 535, "Pin 4 unused" if bid == "B4" else "Part ID unresolved", 25, 370)
    width = 944 / len(caps)
    for i, child in enumerate(caps):
        x = 12 + i * width
        a.rect(x, 655, width - 8, 216, GOLD)
        a.icon(x + 21, 681, "bypass", INK, 30)
        a.text(x + 68, 708, child["role"], 31, width - 93, INK)
        a.text(
            x + 23,
            773,
            child["reference"] + " · " + child["value"],
            42,
            width - 52,
            INK,
        )
        a.text(
            x + 23,
            835,
            child["rail"] + " to " + child["return_net"],
            28,
            width - 52,
            INK,
        )
        if child["basis"] == "inferred":
            a.text(x + 455, 772, "Inferred", 31, 350, INK)
            a.text(
                x + 455,
                835,
                f"{child['distance_mm']:.2f} mm to {child['owner']} {child['supply_pin']}",
                22,
                436,
                INK,
            )
    a.text(23, 926, d["title"] + " · " + k + " / " + bid, 26, 902)
    return a.finish()


def save(stem, svg):
    (DEST / (stem + ".svg")).write_text(svg, encoding="utf8")
    with pymupdf.open(stream=svg.encode(), filetype="svg") as doc:
        doc[0].get_pixmap(alpha=True).save(DEST / (stem + ".png"))


def main():
    DEST.mkdir(exist_ok=True, parents=True)
    with (CAT / "reconciliation/boards.csv").open(encoding="utf-8-sig") as stream:
        index = {row["short"]: row for row in csv.DictReader(stream)}
    lib = json.loads(
        (ROOT / "report/functional_blocks/squares/index.js")
        .read_bytes()
        .split(b"=", 1)[1]
        .rstrip(b";\r\n")
    )
    sheet = Image.new("RGB", (1976, 1324), INK)
    from ..common.working import CONFIG, read
    labels = read(CONFIG / "sensor_measurements.yaml")
    for i, (k, bid) in enumerate([("d42e21", "B4"), ("6e8748", "B5")]):
        row = index[k]
        d = load_analysis(row)
        c = published()[k]
        label = labels["/".join(c["pattern"][1:])]["title"]
        images = [
            board_section(read_board(row), lib["samples"].get(k), row["status"], c)[1],
            pattern_svg("_".join(c["pattern"]), label),
            circuit_svg(d, bid),
        ]
        for j, (suffix, svg) in enumerate(zip(["", "_pattern", "_function"], images)):
            save(k + suffix, svg)
            with Image.open(DEST / (k + suffix + ".png")) as im:
                small = im.resize((640, 640), Image.Resampling.LANCZOS)
                sheet.paste(small, (14 + 652 * j, 14 + 652 * i), small)
    sheet.save(DEST / "review.png")
    for k in ("1452b7", "c0e8d2", "5fe10d", "abac98"):
        row = index[k]
        save(
            k,
            board_section(
                read_board(row), lib["samples"].get(k), row["status"], published()[k]
            )[1],
        )
    sheet.resize((1186, 794), Image.Resampling.LANCZOS).save(
        ROOT / "data_not_in_git/summary_review.png"
    )


if __name__ == "__main__":
    main()

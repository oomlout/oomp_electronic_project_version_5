"""Data graphics for GitHub. Each marker projects a saved pad in front view."""

from html import escape

from ..files import REPORT, publish

COLORS = {
    "interface": "#24edbb",
    "form_factor": "#ba9cff",
    "connector_standard": "#66d5ff",
    "component_role": "#ffda32",
}
INK = "#10142a"
PALE = "#c4cbe4"


def number(x):
    return f"{x:.1f}".rstrip("0").rstrip(".")


class Plate:
    def __init__(self, path, name):
        root = path.split("/")[0]
        self.accent = COLORS[root]
        self.out = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="520" viewBox="0 0 960 520" font-family="Arial, sans-serif"><title>{escape(name)}</title>'
        ]
        self.box(0, 0, 960, 520, INK)
        self.text(28, 40, "oomp_electronic_project", 21, 520, PALE)
        self.box(704, 18, 228, 36, self.accent)
        self.text(
            720,
            43,
            root.replace("_", " ").upper(),
            15 if root == "connector_standard" else 19,
            201,
            INK,
        )
        self.text(28, 105, name, 49, 890)
        self.text(30, 141, path.replace("/", "_"), 21, 890, self.accent)

    def text(self, x, y, s, size, w, color="white"):
        s = str(s)
        size = min(size, w / (0.6 * max(1, len(s))))
        self.out.append(
            f'<text x="{x}" y="{y}" fill="{color}" font-size="{size:.1f}" font-weight="700">{escape(s)}</text>'
        )

    def box(self, x, y, w, h, color):
        self.out.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>'
        )

    def end(self):
        return "".join(self.out) + "</svg>\n"


def branch(path, item, children, count):
    g = Plate(path, item["name"])
    g.box(28, 174, 298, 318, g.accent)
    g.text(51, 305, f"{count:,}", 94, 254, INK)
    g.text(52, 349, "distinct boards", 26, 254, INK)
    g.text(52, 457, f"{len(children)} groups", 21, 244, INK)
    for i, (title, n) in enumerate(children):
        step = 318 / len(children)
        y = 174 + i * step
        g.text(364, y + step * 0.5, title, 27, 465)
        g.text(850, y + step * 0.5, f"{n:,}", 24, 86, g.accent)
        g.box(364, y + step * 0.7, 564, 7, "#303959")
        g.box(364, y + step * 0.7, int(564 * n / max(1, count)), 7, g.accent)
    return g.end()


def plate(path, item, d, title, items):
    g = Plate(path, item["name"])
    g.box(28, 174, 406, 318, g.accent)
    refs = {x["ref"] for x in items if x["ref"]}
    w, h = d.get("size_mm") or (0, 0)
    if w and h:
        scale = min(348 / w, 229 / h)

        def xy(p):
            return (
                number(231 + (p[0] - w / 2) * scale)
                + ","
                + number(317 + (p[1] - h / 2) * scale)
            )

        lines = d.get("outline") or [[[0, 0], [w, 0], [w, h], [0, h], [0, 0]]]
        outline = "".join("M" + " ".join(xy(p) for p in line) for line in lines if line)
        g.out.append(
            f'<path d="{outline}" fill="none" stroke="{INK}" stroke-width="3"/>'
        )
        for bright in (False, True):
            points = [
                p["xy_mm"]
                for r, c in d["components"].items()
                if (r in refs) == bright
                for p in c.get("pads", [])
                if p.get("xy_mm")
            ]
            if points:
                dots = "".join("M" + xy(p) + "h.01" for p in points)
                if bright:
                    g.out.append(
                        f'<path d="{dots}" stroke="white" stroke-width="11" stroke-linecap="round"/>'
                    )
                color = "#db174b" if bright else INK
                g.out.append(
                    f'<path d="{dots}" stroke="{color}" opacity="{1 if bright else 0.45}" stroke-width="{7 if bright else 3}" stroke-linecap="round"/>'
                )
        g.text(
            48,
            470,
            f"{w:g} × {h:g} mm   /   " + ("PCB" if d.get("outline") else "bounds"),
            20,
            365,
            INK,
        )
    else:
        g.text(48, 327, "Bounds unavailable", 24, 358, INK)
    g.text(461, 203, title, 28, 470)
    g.text(
        461,
        238,
        d["short"]
        + "   /   "
        + (
            f"{len(refs)} reference" + ("s" if len(refs) != 1 else "")
            if refs
            else "project name"
        ),
        20,
        468,
        PALE,
    )
    rows = [
        (x["ref"] + " · " + n, net) for x in items if x["ref"] for n, net in x["pins"]
    ]
    if not rows:
        rows = [
            ("Evidence", items[0]["basis"]),
            ("Check", "Mounts and header positions"),
        ]
    for i, (r, net) in enumerate(rows[:5]):
        y = 257 + i * 41
        g.box(461, y, 174, 37, "#293052")
        g.text(472, y + 26, r, 21, 150)
        g.box(635, y + 17, 36, 3, g.accent)
        g.text(682, y + 26, net, 22, 247, g.accent)
    g.text(
        462,
        490,
        f"+ {len(rows) - 5} more contacts in the table"
        if len(rows) > 5
        else "CAD evidence · verify before use",
        17,
        460,
        PALE,
    )
    return g.end()


def preview(images, filename="categories.png"):
    import pymupdf
    from PIL import Image

    sheet = Image.new("RGB", (1452, 396 * ((len(images) + 1) // 2) + 6), "#f5f6ff")
    for i, s in enumerate(images):
        with pymupdf.open(
            stream=s.replace("Arial, sans-serif", "Helvetica").encode(), filetype="svg"
        ) as doc:
            pix = doc[0].get_pixmap(matrix=pymupdf.Matrix(0.75, 0.75))
            sheet.paste(
                Image.frombytes("RGB", (pix.width, pix.height), pix.samples),
                (6 + i % 2 * 726, 6 + i // 2 * 396),
            )
    import io

    data = io.BytesIO()
    sheet.save(data, "PNG")
    publish(REPORT / filename, data.getvalue())

"""GitHub-safe SVG for board modules and numbered circuit examples."""

from html import escape
from math import ceil, sqrt
from collections import defaultdict

INK = "#10142a"
PALETTE = {
    "indicator": "#ff6397",
    "lighting": "#ff6397",
    "power_supply": "#ffda32",
    "connector": "#294cec",
    "communication": "#294cec",
    "programming": "#b197ff",
    "controller": "#16dfb3",
    "test": "#ff874b",
    "sensor": "#64dcff",
    "analog": "#ffab78",
    "configuration": "#d0ed5c",
    "unresolved": "#d9dbe5",
    "level_translation": "#c7ed63",
    "logic": "#30dfbe",
}
ICONS = {
    "power_supply": "M14 0L2 14H10L8 24L22 9H13Z",
    "bypass": "M0 12H9M9 3V21M15 3V21M15 12H24",
    "connector": "M1 5H23V18H1ZM6 10V13M12 10V13M18 10V13M6 18V23M18 18V23",
    "analog": "M0 13Q5 -3 12 13T24 13",
    "indicator": "M12 0V4M12 20V24M0 12H4M20 12H24M6 12A6 6 0 1 1 18 12A6 6 0 1 1 6 12",
    "sensor": "M9 12A3 3 0 1 1 15 12A3 3 0 1 1 9 12M5 5Q-2 12 5 19M19 5Q26 12 19 19",
    "chip": "M4 4H20V20H4ZM8 0V4M16 0V4M8 20V24M16 20V24M0 8H4M0 16H4M20 8H24M20 16H24",
}


class Drawing:
    def __init__(self, title, w, h):
        self.out = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Arial,sans-serif"><title>{escape(title)}</title>'
        ]
        self.rect(0, 0, w, h, INK)

    def rect(self, x, y, w, h, color):
        self.out.append(
            f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{color}" rx="8"/>'
        )

    def text(self, x, y, label, size, w, fg="white", mono=False):
        s = str(label).replace("uF", "µF")
        font = "monospace" if mono else "Arial,sans-serif"
        weight = 400 if mono else 700
        fs = min(size, w / (max(1, len(s)) * (0.615 if mono else 0.64)))
        self.out.append(
            f'<text x="{x:.2f}" y="{y:.2f}" fill="{fg}" font-family="{font}" font-weight="{weight}" font-size="{fs:.2f}">{escape(s)}</text>'
        )

    def icon(self, x, y, role, color, size):
        path = ICONS.get(role, ICONS["chip"])
        self.out.append(
            f'<path transform="translate({x:.2f} {y:.2f}) scale({size / 24:.3f})" fill="none" stroke="{color}" stroke-width="2.2" stroke-linejoin="round" d="{path}"/>'
        )

    def finish(self):
        return "".join(self.out) + "</svg>\n"


def rows(caps):
    groups = defaultdict(list)
    for c in caps:
        groups[c["role"].split()[0], c["value"], c["rail"], c["basis"]].append(
            c["reference"]
        )
    for (role, value, rail, basis), refs in groups.items():
        what = ", ".join(refs) if len(refs) <= 3 else f"{len(refs)} ×"
        yield f"{role} · {what} {value} · {rail}" + (
            " · inferred" if basis == "inferred" else ""
        )


def tile(a, x, y, w, h, g, caps):
    role = g["role"]
    bg = PALETTE.get(role, "#51e1c6")
    fg = "white" if bg == "#294cec" else INK
    a.rect(x, y, w, h, bg)
    pad = min(18, w * 0.046)
    x += pad
    w -= 2 * pad
    child = list(rows(caps))
    if len(child) > 3 and h >= 155:
        child = [
            child[0],
            f"+ {len(child) - 1} more groups"
            + (
                " · includes inferred"
                if any(c["basis"] == "inferred" for c in caps)
                else ""
            ),
        ]
    if child and h < 155:
        inferred = sum(c["basis"] == "inferred" for c in caps)
        child = [
            f"{len(caps)} bypass cap"
            + ("s" if len(caps) > 1 else "")
            + (f" · {inferred} inferred" if inferred else "")
        ]
    ch = min(38, h * 0.177)
    foot = min(34, h * 0.155)
    icon = min(30, h * 0.13)
    region = h - foot - ch * len(child)
    a.icon(
        x,
        y + region * 0.33 - icon * 0.82,
        "bypass" if g["path"][-1] == "bypass" else role,
        fg,
        icon,
    )
    a.text(
        x + icon * 1.46,
        y + region * 0.33,
        g["name"],
        min(38, region * 0.25),
        w - icon * 1.46,
        fg,
    )
    a.text(x, y + region * 0.73, g["detail"], min(27, region * 0.205), w, fg)
    for i, s in enumerate(child):
        top = y + region + i * ch
        a.rect(x, top, w, ch - 3, INK)
        a.icon(x + ch * 0.24, top + ch * 0.21, "bypass", bg, ch * 0.46)
        a.text(x + ch * 0.94, top + ch * 0.63, s, min(19, ch * 0.49), w - ch * 1.2)
    taxonomy = "_".join(g["path"])
    a.text(x, y + h - foot * 0.32, taxonomy, min(16, foot * 0.5), w, fg, True)


def heading(a, kind, title, taxonomy):
    color = {"PROJECT": "#43edc3", "PATTERN": "#b89aff", "FUNCTION": "#ffda32"}[kind]
    a.text(22, 37, "oomp_electronic_project", 23, 665, color, True)
    a.rect(760, 12, 181, 38, color)
    a.text(789, 39, kind, 22, 139, INK)
    a.text(22, 85, title, 39, 914)
    a.text(22, 119, taxonomy, 21, 916, color, True)


def board_svg(d, projection, pattern, status):
    groups = projection["groups"]
    a = Drawing(d["title"], 960, 960)
    heading(a, "PROJECT", d["title"], "_".join(pattern) or "Board pattern unassigned")
    n = len(groups)
    if not n:
        a.text(
            24,
            500,
            "Non-electrical board"
            if status == "non-electrical"
            else "No verified circuit partition",
            32,
            910,
        )
        return a.finish()
    cols = 1 if n == 1 else 2 if n <= 8 else max(3, round(sqrt(n)))
    nrows = ceil(n / cols)
    for i, g in enumerate(groups):
        row = i // cols
        count = min(cols, n - row * cols)
        w, h = 944 / count, 810 / nrows
        x, y = 12 + (i % cols) * w, 142 + row * h
        children = [c for bid in g["ids"] for c in projection["support"].get(bid, [])]
        tile(a, x, y, w - 8, h - 8, g, children)
    return a.finish()


def example_svg(path, identity, caps):
    height = 220 + min(3, len(list(rows(caps)))) * 38
    title = identity["name"] + " · " + identity["model"]
    a = Drawing(title, 660, height)
    tile(
        a,
        10,
        10,
        640,
        height - 20,
        dict(
            role=path[1],
            path=path,
            name=identity["name"],
            detail=identity["ref"] + " · " + identity["model"],
        ),
        caps,
    )
    return a.finish()

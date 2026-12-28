"""Generic role illustrations. No board identity or instance data enters the drawing."""

from html import escape

from .graphics import INK, PALE, Plate

CAP = "M0 -60 V-10 M-34 -10 H34 M-34 10 H34 M0 10 V60"
RES = "M0 -65 V-45 L-16 -34 L16 -17 L-16 0 L16 17 L-16 34 L0 45 V65"
SWITCH = "M0 -65 V-30 M0 30 V65 M0 30 L-33 -25"
LED = "M0 -65 V-24 M-24 -24 H24 L0 21 Z M-25 22 H25 M0 22 V65 M27 -12 L42 -27 H33 M42 -27 V-18 M31 9 L47 -7 H38 M47 -7 V2"


def role(path, item):
    g = Plate(path, item["name"])
    yellow = g.accent
    key = path.split("/")[-1]

    def line(d, color="white", w=5):
        g.out.append(
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
        )

    def dot(x, y, r=7, color="white"):
        g.out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')

    def text(x, y, label, color="white", size=24):
        g.out.append(
            f'<text x="{x}" y="{y}" text-anchor="middle" font-weight="bold" font-size="{size}" fill="{color}">{escape(label)}</text>'
        )

    def chip(x, y, label, bright=False, w=180):
        g.box(x - w / 2, y - 40, w, 80, yellow if bright else "#303959")
        text(x, y + 8, label, INK if bright else "white", 23)

    def symbol(x, y, shape, bright=True, angle=0):
        g.out.append(f'<g transform="translate({x} {y}) rotate({angle})">')
        if bright:
            dot(0, 0, 61, yellow)
        line(shape, INK if bright else "white")
        if shape == SWITCH:
            for p in [-30, 30]:
                dot(0, p, 6, INK)
        g.out.append("</g>")

    def ground(x, y):
        line(f"M{x} {y}v10m-24 0h48m-39 10h30m-22 10h14")

    if key.endswith("bypass_capacitor") or key == "regulating_element":
        local = key.startswith("local")
        x = 635 if key.startswith("output") else 325
        line("M105 250 H855")
        dot(105, 250)
        if local:
            chip(765, 250, "IC supply")
            text(105, 221, "Supply", PALE)
        else:
            chip(480, 250, "Regulator", key == "regulating_element")
            text(105, 221, "Input", PALE)
            text(855, 221, "Output", PALE)
            dot(855, 250)
        if key == "regulating_element":
            line("M480 290 V363 M755 236 L769 250 L755 264")
            ground(480, 363)
            caption = "Keeps the output voltage steady as the load changes."
        else:
            dot(x, 250)
            line(f"M{x} 250 V272")
            symbol(x, 332, CAP)
            ground(x, 392)
            caption = {
                "input": "Stores charge at the regulator input.",
                "output": "Supplies brief bursts of current at the regulator output.",
                "local": "Supplies brief bursts of current close to an IC.",
            }[key.split("_")[0]]
    elif key in ("led", "current_limiting_resistor"):
        line("M105 302 H265 M395 302 H560 M690 302 H835 V340")
        dot(105, 302)
        text(105, 267, "Supply", PALE)
        symbol(330, 302, RES, key != "led", -90)
        symbol(625, 302, LED, key == "led", -90)
        ground(835, 340)
        text(330, 405, "Resistor", yellow if key != "led" else PALE)
        text(625, 405, "LED", yellow if key == "led" else PALE)
        caption = (
            "Turns current into a visible status signal."
            if key == "led"
            else "Limits the current flowing through the LED."
        )
    elif key == "receptacle":
        chip(150, 298, "Cable")
        chip(455, 298, "Socket", True)
        for y, name in [(214, "Power"), (298, "Data"), (382, "Return")]:
            line(f"M545 {298 + (y - 298) // 4} H620 V{y} H715")
            dot(715, y)
            text(810, y + 8, name, PALE)
        line("M240 298 H365 M315 286 L327 298 L315 310")
        caption = "Connects a removable cable to the circuit."
    elif key == "data_line_protection":
        line("M112 246 H785 M480 246 V388")
        chip(155, 246, "USB data")
        chip(800, 246, "Device")
        dot(480, 246)
        chip(480, 327, "Clamp", True)
        ground(480, 388)
        caption = "Diverts short voltage spikes away from the data input."
    else:
        top, bottom, right, shape, caption = {
            "reset_switch": (
                "Reset",
                "Return",
                "Reset input",
                SWITCH,
                "Pressing the switch pulls reset low in this example.",
            ),
            "reset_bias_resistor": (
                "Supply",
                "Reset",
                "Reset input",
                RES,
                "Holds reset high here until another device pulls it low.",
            ),
            "bus_pull_up_resistor": (
                "Supply",
                "SDA or SCL",
                "Bus device",
                RES,
                "Brings the bus line high when every device releases it.",
            ),
            "address_strap": (
                "Address",
                "Return",
                "Address pin",
                SWITCH,
                "Closing the link selects a low address bit here.",
            ),
            "cc_termination_resistor": (
                "CC",
                "Return",
                "USB-C port",
                RES,
                "A pull-down here identifies a power sink to the source.",
            ),
        }[key]
        up = top == "Supply"
        y = 387 if up else 208
        line(f"M160 {y} H764 M462 208 V387")
        dot(160, y)
        dot(462, y)
        chip(772, y, right)
        text(159, y - 18, bottom if up else top, PALE)
        symbol(462, 298, shape)
        if up:
            line("M432 208 H492")
            text(366, 216, top, PALE)
        else:
            ground(462, 387)
    g.box(28, 444, 904, 58, yellow)
    text(480, 482, caption, INK, 25)
    return g.end()

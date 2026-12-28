"""Short explanations for GitHub readers, independent of the interactive viewer."""

from collections import Counter
from ..examples.working import PARTS, NAV, clean, link

ROLES = {
    "analog/adc": "An analog-to-digital converter turns a voltage into a digital reading. Check the input range and reference before comparing readings.",
    "analog/multiplexer": "A multiplexer selects one of several analog inputs and routes it to a shared output.",
    "logic/counter": "The counter advances on clock pulses. Its outputs select the next position in the sequence.",
    "logic/decoder": "The decoder turns a binary address into a selection signal.",
    "power_supply/linear_regulator": "A linear regulator reduces an input voltage to a regulated output. Check the input and output capacitors separately.",
    "power_supply/switching_converter": "A switching converter changes the supply voltage. Compare the energy storage, feedback and filtering around the IC.",
    "power_supply/bypass": "A bypass capacitor sits between a rail and its return. It stores charge locally and cannot generate a supply voltage.",
    "sensor/environmental": "The sensor measures environmental conditions and makes the readings available to the host.",
    "level_translation/mosfet": "The MOSFET circuit connects signals that use different logic voltages.",
    "connector/header": "A header exposes board signals on a row or grid of contacts. Compare the purpose, pitch and pin order before connecting another board.",
    "connector/i2c": "This connector exposes the I²C clock and data lines. Check the supply pin and pull-ups on both boards.",
    "connector/jst": "JST covers several connector series. Confirm the series, pitch, polarity and contact count before choosing a cable.",
    "connector/power": "The connector carries power. Verify polarity, ratings and whether the board supplies or receives power.",
    "communication/usb_uart": "A USB-to-UART bridge connects a computer to a serial data interface.",
    "indicator/addressable_led": "The LED receives colour and brightness data through its control input.",
    "indicator/status": "The indicator makes the state of a supply or signal visible.",
}


def explanation(path):
    return ROLES.get("/".join(path[1:3]), "")


def purpose(group):
    text = explanation(group["path"])
    return text.split(". ")[0].rstrip(".") + "." if text else ""


def frequency(base, rows, circuits):
    counts = Counter()
    for r in rows:
        c = circuits[r["board"]]
        counts.update(
            sorted(
                {
                    tuple(g["path"][:3] if g["path"][2] == "bypass" else g["path"][:2])
                    for g in c["groups"]
                }
            )
        )
    if not counts or len(rows) < 2:
        return []
    lines = [
        "## What the boards share",
        "",
        f"Most frequent functions across {len(rows):,} examples at this level. Each board counts once per function. These counts describe the saved designs.",
        "",
        "| Function | Boards | Share |",
        "|---|---:|---:|",
    ]
    for path, count in counts.most_common(6):
        label = (
            "Rail bypass"
            if path[-1] == "bypass"
            else "Power circuits"
            if path[-1] == "power_supply"
            else path[-1].replace("_", " ").capitalize()
        )
        lines.append(
            f"| [{label}]({link(base, NAV.joinpath(*path, 'README.md'))}) | {count} | {count / len(rows):.0%} |"
        )
    return lines + [""]


def board_contents(base, circuit, lookup):
    if not circuit["groups"]:
        return []
    lines = [
        "",
        "## Inside this example",
        "",
        "Select a block number to see its numbered circuit example and source references.",
        "",
        "| Function | Implementation | Blocks |",
        "|---|---|---|",
    ]
    for g in circuit["groups"]:
        dest = link(base, NAV.joinpath(*g["path"], "README.md"))
        links = []
        for b in g["ids"]:
            address = lookup[b]
            links.append(f"[{b}]({link(base, PARTS / address / 'README.md')})")
        notes = [cap for b in g["ids"] for cap in circuit["support"].get(b, [])]
        extra = ""
        if notes:
            extra = "<br>" + " · ".join(
                clean(
                    cap["role"]
                    + " "
                    + cap["reference"]
                    + (" (inferred)" if cap["basis"] == "inferred" else "")
                )
                for cap in notes
            )
        lines.append(
            f"| [{clean(g['name'])}]({dest}) | {clean(g['detail'])}{extra} | {', '.join(links)} |"
        )
    return lines + [""]

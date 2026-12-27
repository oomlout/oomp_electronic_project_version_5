# Adafruit SWD Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · SWD debug

Connect a debugger to clock and data · See pad mapping · connects to X1 20317

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | Net-(X1-NRESET) | X1.10 (NRESET) |
| 2 | Net-(X1-SWDCLK) | X1.4 (SWDCLK) |
| 1 | Net-(X1-SWDIO) | X1.2 (SWDIO) |
| 3 | Net-(X1-SWO) | X1.6 (SWO) |
| 4 | Net-(X1-TDI) | X1.8 (TDI) |

## JP2 · SWD reference and key

X1 VCC, GND, GNDDETECT and KEY accompany the separate SWD signals on JP1.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | Net-(JP2-Pad2) | X1.3 (GND) |
| 3 | Net-(JP2-Pad3) | X1.5 (GND) |
| 5 | Net-(X1-GNDDETECT) | X1.9 (GNDDETECT) |
| 4 | Net-(X1-KEY) | X1.7 (KEY) |
| 1 | Net-(X1-VCC) | X1.1 (VCC) |

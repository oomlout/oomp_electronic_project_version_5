# Papilio Audio Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Sleeve return and spare rail

Pin 1 reaches both jack sleeves. Pin 3 is labelled 3.3V with no peer. Pins 2 and 4 are open.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | — |
| 1 | GND | AJ1.SLEEVE, AJ2.SLEEVE, C1.2, C2.2, C3.2, C4.2 |
| 2 | unconnected-(JP1-Pad2) | — |
| 4 | unconnected-(JP1-Pad4) | — |

## JP2 · Dual jack and sense

A1± and A2± reach ring and tip via separate RC branches. A1SEN and A2SEN reach ring switches.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | A1+ | C1.1, R1.1 |
| 6 | A1- | C2.1, R2.1 |
| 7 | A1SEN | AJ1.RSH |
| 3 | A2+ | C3.1, R3.1 |
| 1 | A2- | C4.1, R4.1 |
| 2 | A2SEN | AJ2.RSH |
| 4 | unconnected-(JP2-Pad4) | — |
| 5 | unconnected-(JP2-Pad5) | — |

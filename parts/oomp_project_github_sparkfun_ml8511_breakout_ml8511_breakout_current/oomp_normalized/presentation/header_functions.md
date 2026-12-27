# ML8511 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · UV output and enable

Pins 1–4 expose 3.3V, GND, U1 OUT and ENABLE with R1 to 3.3V.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, R1.2, U1.7 (VDD) |
| 4 | ENABLE | R1.1, U1.4 (EN) |
| 2 | GND | C1.2, C2.2, U1.5 (GND) |
| 3 | OUT | U1.8 (OUT) |

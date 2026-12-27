# Spark Fun PIR Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Motion output

Read PIR_OUT with 3.3V and ground.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C1.1, D1.2 (C), U1.VDD (VCC) |
| 1 | GND | C1.2, D1.1 (A), R5.1, U1.GND |
| 2 | PIR_OUT | R5.2, U1.OUT |

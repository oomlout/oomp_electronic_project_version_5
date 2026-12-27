# NAND Cat · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** missing schematic export

## J1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, VCC, /SCL, /SDA, /GPIO2, /GPIO1

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | D1.1, Q2.2, R3.2, R5.2 |
| 2 | VCC | R1.1, SW1.1, SW2.1 |
| 3 | /SCL | — |
| 4 | /SDA | — |
| 5 | /GPIO2 | — |
| 6 | /GPIO1 | — |

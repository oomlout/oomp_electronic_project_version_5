# Adafruit USB Host BFF · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Control and status

Use the control or status pins · Exposes 5V_EN, CS, IRQ · connects to U1 MAX3421E / Q2 BSS138

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 5V_EN | Q2.1 (G), R7.2, SJ1.2, SJ2.1 |
| 2 | CS | JP1.2, JP1.2C (2), U1.14 (#SS) |
| 1 | IRQ | JP1.3, JP1.3C (3), R2.2, U1.18 (INT) |

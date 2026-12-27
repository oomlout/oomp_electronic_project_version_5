# Spark Fun MOSFET Power Control Kit · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Load connection

Access HIGH-CURRENT beside VCC on the MOSFET board. No current rating is established.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HIGH-CURRENT | JP1.1, JP8.1, Q1.2 (D) |
| 2 | VCC | JP1.2, JP2.1, JP4.1, JP5.1, JP8.2 |

## JP5 · Control and status

Use the control or status pins · Exposes CONTROL, GND, VCC · connects to Q1 RFP30N6LE

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CONTROL | JP2.3, JP4.3, Q1.1 (G), R1.P$2 (2) |
| 2 | GND | JP2.2, JP4.2, Q1.3 (S), R1.P$1 (1) |
| 1 | VCC | JP1.2, JP2.1, JP3.2, JP4.1, JP8.2 |

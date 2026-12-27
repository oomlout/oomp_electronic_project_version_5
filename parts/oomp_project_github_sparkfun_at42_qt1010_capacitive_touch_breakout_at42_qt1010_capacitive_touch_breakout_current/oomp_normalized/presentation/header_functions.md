# AT42 QT1010 Capacitive Touch Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP5 · Sensor plate

PAD reaches SNSK via R1 and shares the JP9 land.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | PAD | JP9.P$1 (1), R1.2 |

## J1 · Touch output

OUT comes from U1. LED controls Q1 via R2. JP7 may link them. Header pin order differs.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, JP6.4, JP8.1, Q1.2 (E), U1.4 (VSS) |
| 4 | LED | JP6.1, JP7.2, R2.1 |
| 2 | OUT | JP6.3, JP7.1, U1.5 (OUT) |
| 3 | VCC | C1.1, JP6.2, JP8.3, R3.2, U1.7 (VDD) |

## JP6 · Touch output

OUT comes from U1. LED controls Q1 via R2. JP7 may link them. Header pin order differs.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.2, C3.2, J1.1, JP8.1, Q1.2 (E), U1.4 (VSS) |
| 1 | LED | J1.4, JP7.2, R2.1 |
| 3 | OUT | J1.2, JP7.1, U1.5 (OUT) |
| 2 | VCC | C1.1, J1.3, JP8.3, R3.2, U1.7 (VDD) |

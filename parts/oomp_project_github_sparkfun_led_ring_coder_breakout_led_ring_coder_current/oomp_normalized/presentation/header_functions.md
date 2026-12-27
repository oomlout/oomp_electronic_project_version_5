# LED Ring Coder · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Ring shift control

DAT enters IC1. CLK, LATCH, EN and CLEAR reach both registers. Check JP7 and JP10.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CLEAR | IC1.10 (SCL), IC2.10 (SCL), JP10.2 |
| 3 | CLK | IC1.11 (SCK), IC2.11 (SCK) |
| 1 | DAT | IC1.14 (SER) |
| 5 | EN | IC1.13 (G), IC2.13 (G), JP7.2 |
| 4 | LATCH | IC1.12 (RCK), IC2.12 (RCK) |
| 6 | VCC | C1.1, C2.1, IC1.16 (VCC), IC2.16 (VCC), JP10.1, U1.VCC |

## JP9 · Encoder and RGB

A, B and SWITCH reach U1. BLUE, GREEN and RED pass R17, R18 and R19.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | A | U1.A |
| 6 | B | U1.B |
| 3 | BLUE | R17.2 |
| 7 | GND | C1.2, C2.2, IC1.8 (GND), IC2.8 (GND), JP7.1, LED1.COM0, LED1.COM1, LED1.COM2, LED1.COM3, R20.1, U1.C |
| 2 | GREEN | R18.2 |
| 4 | RED | R19.2 |
| 1 | SWITCH | R20.2, U1.SW |

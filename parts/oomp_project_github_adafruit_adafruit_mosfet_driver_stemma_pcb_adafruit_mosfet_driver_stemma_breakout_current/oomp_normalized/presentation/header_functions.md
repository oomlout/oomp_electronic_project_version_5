# Adafruit MOSFET Driver STEMMA Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** D3 Schottky symbol versus 1N400x value

## JP1 · MOSFET control

SIGNAL reaches Q1 gate alongside VIN and GND.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, D1.C, D2.C, JP3.1, Q1.2 (S), R2.1, X4.1 |
| 1 | SIGNAL | JP3.3, Q1.1 (G), R2.2, SJ2.2, X4.3 |
| 2 | VIN | C1.1, D3.C, JP3.2, SJ1.2, X1.L2.1 (P2.1), X1.L2.2 (P2.2), X4.2 |

## JP3 · MOSFET control and load

SIGNAL reaches Q1 gate. OUT reaches Q1 drain alongside VIN and GND.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, D1.C, D2.C, JP1.3, Q1.2 (S), R2.1, X4.1 |
| 4 | OUT | D3.A, Q1.3 (D), X1.L1.1 (P1.1), X1.L1.2 (P1.2) |
| 3 | SIGNAL | JP1.1, Q1.1 (G), R2.2, SJ2.2, X4.3 |
| 2 | VIN | C1.1, D3.C, JP1.2, SJ1.2, X1.L2.1 (P2.1), X1.L2.2 (P2.2), X4.2 |

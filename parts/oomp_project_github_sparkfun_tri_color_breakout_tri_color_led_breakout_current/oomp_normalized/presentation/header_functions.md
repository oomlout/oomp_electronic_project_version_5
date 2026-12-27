# Tri color LED Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP6 · RGB control

RED, GRN and BLU control three transistor bases through R4 to R6. Pins 4 and 5 supply GND and 5V.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 5V | R1.P$2 (2), R2.P$2 (2), R3.P$2 (2) |
| 3 | BLU | R6.P$1 (1) |
| 4 | GND | Q1.1 (E), Q2.1 (E), Q3.1 (E) |
| 2 | GRN | R5.P$1 (1) |
| 1 | RED | R4.P$1 (1) |

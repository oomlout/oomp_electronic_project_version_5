# Adafruit STEMMA Reflective Photo Interrupt Sensor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Reflective sensor output

SIGNAL is OP1 collector with R4 to VIN and a possible LED load through SJ2. VIN and GND also reach X4.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, D2.C, JP2.3, OP1.EMIT, OP1.LEDC, X4.1 |
| 1 | SIGNAL | JP2.1, OP1.COL, R4.2, SJ2.2, X4.3 |
| 2 | VIN | C1.1, D1.A, JP2.2, R4.1, R5.2 (S), SJ1.2, X4.2 |

## JP2 · Reflective sensor output

SIGNAL is OP1 collector with R4 to VIN and a possible LED load through SJ2. VIN and GND also reach X4.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, D2.C, JP1.3, OP1.EMIT, OP1.LEDC, X4.1 |
| 1 | SIGNAL | JP1.1, OP1.COL, R4.2, SJ2.2, X4.3 |
| 2 | VIN | C1.1, D1.A, JP1.2, R4.1, R5.2 (S), SJ1.2, X4.2 |

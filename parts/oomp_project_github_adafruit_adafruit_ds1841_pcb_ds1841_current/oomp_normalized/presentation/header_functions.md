# DS1841 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Pot address

SCL and SDA reach IC1. Pins 5 and 6 are A0 and A1.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | A0 | IC1.5 (A0), R5.7 (2), SJ1.1 |
| 6 | A1 | IC1.4 (A1), R5.8 (2), SJ2.1 |
| 2 | GND | C1.2, C2.2, CONN1.1 (GND), CONN2.1 (GND), IC1.2 (GND), IC1.6 (GND), IC1.GND, JP1.1, R1.2, R5.1, R5.2 (1) |
| 3 | SCL | CONN1.4 (SCL), CONN2.4 (SCL), IC1.10 (SCL), R5.4 (1) |
| 4 | SDA | CONN1.3 (SDA), CONN2.3 (SDA), IC1.1 (SDA), R5.3 (1) |
| 1 | VCC | C1.1, C2.1, CONN1.2 (V+), CONN2.2 (V+), D1.A, IC1.3 (VCC), JP1.4, R5.5 (2), R5.6 (2), SJ1.2, SJ2.2 |

## JP1 · Pot terminals

Pins 2 and 3 go to RW and RH. Pins 1 and 4 expose GND and VCC.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, CONN1.1 (GND), CONN2.1 (GND), IC1.2 (GND), IC1.6 (GND), IC1.GND, JP2.2, R1.2, R5.1, R5.2 (1) |
| 3 | RH | IC1.8 (RH) |
| 2 | RW | IC1.7 (RW) |
| 4 | VCC | C1.1, C2.1, CONN1.2 (V+), CONN2.2 (V+), D1.A, IC1.3 (VCC), JP2.1, R5.5 (2), R5.6 (2), SJ1.2, SJ2.2 |

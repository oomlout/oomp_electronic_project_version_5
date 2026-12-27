# I2C SPI LCD Backpack · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Four-bit LCD

DB4–7, E and RS are shared by IC1 and IC2. Pin 3 reaches contrast. Pin 16 reaches Q1. Pins 7–10 open.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | DB4 | IC1.13 (GP3), IC2.6 (QG) |
| 12 | DB5 | IC1.14 (GP4), IC2.5 (QF) |
| 13 | DB6 | IC1.15 (GP5), IC2.4 (QE) |
| 14 | DB7 | IC1.16 (GP6), IC2.3 (QD) |
| 6 | E | IC1.12 (GP2), IC2.2 (QC) |
| 1 | GND | C1.-, C2.2, CONTRAST0.3 (E), IC1.9 (GND), IC2.8 (GND), J1.1, Q1.E, R1.1, R2.1, R3.1, SPI0.1 |
| 5 | GND | C1.-, C2.2, CONTRAST0.3 (E), IC1.9 (GND), IC2.8 (GND), J1.1, Q1.E, R1.1, R2.1, R3.1, SPI0.1 |
| 3 | Net-(CONTRAST0-S) | CONTRAST0.2 (S) |
| 16 | Net-(JP1-Pad16) | Q1.C |
| 4 | RS | IC1.11 (GP1), IC2.1 (QB) |
| 15 | VCC | A0.1, A1.1, A2.1, C1.+, C2.1, CONTRAST0.1 (A), IC1.18 (VCC), IC2.10 (SCL), IC2.16 (VCC), J1.2, R4.2, R5.2 and 1 more in the pin evidence |
| 2 | VCC | A0.1, A1.1, A2.1, C1.+, C2.1, CONTRAST0.1 (A), IC1.18 (VCC), IC2.10 (SCL), IC2.16 (VCC), J1.2, R4.2, R5.2 and 1 more in the pin evidence |
| 7 | unconnected-(JP1-Pad7) | — |
| 8 | unconnected-(JP1-Pad8) | — |
| 9 | unconnected-(JP1-Pad9) | — |
| 10 | unconnected-(JP1-Pad10) | — |

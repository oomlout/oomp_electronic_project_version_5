# Adafruit AW9523 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C and GPIO

SCL/SDA reach IC1 alongside INT and P0/P1 contacts.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, IC1.9 (GND), IC1.THERM (GND), R2.2 and 1 more in the pin evidence |
| 5 | INT | IC1.22 (~{INT}) |
| 11 | P0_0 | IC1.5 (P0_0) |
| 7 | P1_0 | IC1.1 (P1_0) |
| 8 | P1_1 | IC1.2 (P1_1) |
| 9 | P1_2 | IC1.3 (P1_2) |
| 10 | P1_3 | IC1.4 (P1_3) |
| 6 | RST | IC1.23 (~{RST}), R3.4 (1) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC1.19 (SCL), R3.8 (2) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC1.20 (SDA), R3.7 (2) |
| 1 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.21 (VDD), JP2.1, JP2.10, JP2.11, JP2.2, JP2.3, JP2.4, JP2.5 and 15 more in the pin evidence |

## JP2 · Power rails

Shared contacts on VCC.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.21 (VDD), JP1.1, JP3.1, JP3.2, JP3.3, JP3.4, JP3.5, R1.1 and 5 more in the pin evidence |
| 10 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.21 (VDD), JP1.1, JP3.1, JP3.2, JP3.3, JP3.4, JP3.5, R1.1 and 5 more in the pin evidence |
| 11 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.21 (VDD), JP1.1, JP3.1, JP3.2, JP3.3, JP3.4, JP3.5, R1.1 and 5 more in the pin evidence |
| 2 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.21 (VDD), JP1.1, JP3.1, JP3.2, JP3.3, JP3.4, JP3.5, R1.1 and 5 more in the pin evidence |
| 3 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.21 (VDD), JP1.1, JP3.1, JP3.2, JP3.3, JP3.4, JP3.5, R1.1 and 5 more in the pin evidence |
| 4 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.21 (VDD), JP1.1, JP3.1, JP3.2, JP3.3, JP3.4, JP3.5, R1.1 and 5 more in the pin evidence |
| 5 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.21 (VDD), JP1.1, JP3.1, JP3.2, JP3.3, JP3.4, JP3.5, R1.1 and 5 more in the pin evidence |
| 6 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.21 (VDD), JP1.1, JP3.1, JP3.2, JP3.3, JP3.4, JP3.5, R1.1 and 5 more in the pin evidence |
| 7 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.21 (VDD), JP1.1, JP3.1, JP3.2, JP3.3, JP3.4, JP3.5, R1.1 and 5 more in the pin evidence |
| 8 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.21 (VDD), JP1.1, JP3.1, JP3.2, JP3.3, JP3.4, JP3.5, R1.1 and 5 more in the pin evidence |
| 9 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.21 (VDD), JP1.1, JP3.1, JP3.2, JP3.3, JP3.4, JP3.5, R1.1 and 5 more in the pin evidence |

## JP7 · Digital I/O

The P0 and P1 lines reach IC1. Check the per-pin mapping for omitted channels.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | P0_1 | IC1.6 (P0_1) |
| 2 | P0_2 | IC1.7 (P0_2) |
| 3 | P0_3 | IC1.8 (P0_3) |
| 4 | P0_4 | IC1.10 (P0_4) |
| 5 | P0_5 | IC1.11 (P0_5) |
| 6 | P0_6 | IC1.12 (P0_6) |
| 7 | P0_7 | IC1.13 (P0_7) |
| 8 | P1_4 | IC1.14 (P1_4) |
| 9 | P1_5 | IC1.15 (P1_5) |
| 10 | P1_6 | IC1.16 (P1_6) |
| 11 | P1_7 | IC1.17 (P1_7) |

## JP3 · Power rails

Shared contacts on VCC.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.21 (VDD), JP1.1, JP2.1, JP2.10, JP2.11, JP2.2, JP2.3, JP2.4 and 11 more in the pin evidence |
| 2 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.21 (VDD), JP1.1, JP2.1, JP2.10, JP2.11, JP2.2, JP2.3, JP2.4 and 11 more in the pin evidence |
| 3 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.21 (VDD), JP1.1, JP2.1, JP2.10, JP2.11, JP2.2, JP2.3, JP2.4 and 11 more in the pin evidence |
| 4 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.21 (VDD), JP1.1, JP2.1, JP2.10, JP2.11, JP2.2, JP2.3, JP2.4 and 11 more in the pin evidence |
| 5 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.21 (VDD), JP1.1, JP2.1, JP2.10, JP2.11, JP2.2, JP2.3, JP2.4 and 11 more in the pin evidence |

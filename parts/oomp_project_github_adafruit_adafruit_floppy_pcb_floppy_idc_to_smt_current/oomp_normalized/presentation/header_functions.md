# floppy IDC to SMT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Floppy supply

Pin 4 supplies 5V. Pin 3 returns GND and pins 1 and 2 have no assigned net.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5.0V | C2.1, FDD2.1 (5V), FDD2.3 (5V), FDD2.5 (5V), JP3.1, R3.5 (2), R3.6 (2), R3.7 (2), R3.8 (2), R4.2, U1.1 (T/R), U1.20 (VCC) |
| 3 | GND | C1.2, C2.2, FDD1.1 (GND), FDD1.11 (GND), FDD1.13 (GND), FDD1.15 (GND), FDD1.17 (GND), FDD1.19 (GND), FDD1.21 (GND), FDD1.23 (GND), FDD1.25 (GND), FDD1.27 (GND) and 21 more in the pin evidence |
| 1 | unconnected-(JP2-Pad1) | — |
| 2 | unconnected-(JP2-Pad2) | — |

## JP3 · Floppy host

Controls feed U1. INDEX, RDDATA, WRPROT, TRACK0 and READY return via U2. Pin 2 is VDDIO.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5.0V | C2.1, FDD2.1 (5V), FDD2.3 (5V), FDD2.5 (5V), JP2.4, R3.5 (2), R3.6 (2), R3.7 (2), R3.8 (2), R4.2, U1.1 (T/R), U1.20 (VCC) |
| 4 | DENSITY_3V | R1.1, U1.2 (A1) |
| 8 | DIR_3V | R1.4 (1), U1.5 (A4) |
| 3 | GND | C1.2, C2.2, FDD1.1 (GND), FDD1.11 (GND), FDD1.13 (GND), FDD1.15 (GND), FDD1.17 (GND), FDD1.19 (GND), FDD1.21 (GND), FDD1.23 (GND), FDD1.25 (GND), FDD1.27 (GND) and 21 more in the pin evidence |
| 5 | INDEX_3V | U2.5 (A4) |
| 7 | MOTOR_3V | R1.3 (1), U1.4 (A3) |
| 14 | RDDATA_3V | U2.8 (A7) |
| 16 | READY_3V | U2.9 (A8) |
| 6 | SELECT_3V | R1.2 (1), U1.3 (A2) |
| 15 | SIDE_3V | R2.8 (2), U1.9 (A8) |
| 9 | STEP_3V | R2.5 (2), U1.6 (A5) |
| 12 | TRACK0_3V | U2.6 (A5) |
| 2 | VDDIO | C1.1, R1.5 (2), R1.6 (2), R1.7 (2), R1.8 (2), R2.1, R2.2 (1), R2.3 (1), R2.4 (1), U2.20 (VCC) |
| 10 | WRDATA_3V | R2.6 (2), U1.7 (A6) |
| 11 | WRGATE_3V | R2.7 (2), U1.8 (A7) |
| 13 | WRPROT_3V | U2.7 (A6) |

## FDD1 · Floppy IDC

Disk signals share FDD2. U1 sends controls and U2 returns status and read data.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header/floppy`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | DENSITY | FDD2.11 (DENSITY), U1.18 (B1) |
| 18 | DIRECTION | FDD2.12 (DIRECTION), U1.15 (B4) |
| 1 | GND | C1.2, C2.2, FDD2.15 (GND), FDD2.17 (GND), FDD2.19 (GND), FDD2.21 (GND), FDD2.23 (GND), FDD2.25 (GND), FDD2.M1 (GND), FDD2.M2 (GND), JP2.3, JP3.3 and 5 more in the pin evidence |
| 11 | GND | C1.2, C2.2, FDD2.15 (GND), FDD2.17 (GND), FDD2.19 (GND), FDD2.21 (GND), FDD2.23 (GND), FDD2.25 (GND), FDD2.M1 (GND), FDD2.M2 (GND), JP2.3, JP3.3 and 5 more in the pin evidence |
| 13 | GND | C1.2, C2.2, FDD2.15 (GND), FDD2.17 (GND), FDD2.19 (GND), FDD2.21 (GND), FDD2.23 (GND), FDD2.25 (GND), FDD2.M1 (GND), FDD2.M2 (GND), JP2.3, JP3.3 and 5 more in the pin evidence |
| 15 | GND | C1.2, C2.2, FDD2.15 (GND), FDD2.17 (GND), FDD2.19 (GND), FDD2.21 (GND), FDD2.23 (GND), FDD2.25 (GND), FDD2.M1 (GND), FDD2.M2 (GND), JP2.3, JP3.3 and 5 more in the pin evidence |
| 17 | GND | C1.2, C2.2, FDD2.15 (GND), FDD2.17 (GND), FDD2.19 (GND), FDD2.21 (GND), FDD2.23 (GND), FDD2.25 (GND), FDD2.M1 (GND), FDD2.M2 (GND), JP2.3, JP3.3 and 5 more in the pin evidence |
| 19 | GND | C1.2, C2.2, FDD2.15 (GND), FDD2.17 (GND), FDD2.19 (GND), FDD2.21 (GND), FDD2.23 (GND), FDD2.25 (GND), FDD2.M1 (GND), FDD2.M2 (GND), JP2.3, JP3.3 and 5 more in the pin evidence |
| 21 | GND | C1.2, C2.2, FDD2.15 (GND), FDD2.17 (GND), FDD2.19 (GND), FDD2.21 (GND), FDD2.23 (GND), FDD2.25 (GND), FDD2.M1 (GND), FDD2.M2 (GND), JP2.3, JP3.3 and 5 more in the pin evidence |
| 23 | GND | C1.2, C2.2, FDD2.15 (GND), FDD2.17 (GND), FDD2.19 (GND), FDD2.21 (GND), FDD2.23 (GND), FDD2.25 (GND), FDD2.M1 (GND), FDD2.M2 (GND), JP2.3, JP3.3 and 5 more in the pin evidence |
| 25 | GND | C1.2, C2.2, FDD2.15 (GND), FDD2.17 (GND), FDD2.19 (GND), FDD2.21 (GND), FDD2.23 (GND), FDD2.25 (GND), FDD2.M1 (GND), FDD2.M2 (GND), JP2.3, JP3.3 and 5 more in the pin evidence |
| 27 | GND | C1.2, C2.2, FDD2.15 (GND), FDD2.17 (GND), FDD2.19 (GND), FDD2.21 (GND), FDD2.23 (GND), FDD2.25 (GND), FDD2.M1 (GND), FDD2.M2 (GND), JP2.3, JP3.3 and 5 more in the pin evidence |
| 29 | GND | C1.2, C2.2, FDD2.15 (GND), FDD2.17 (GND), FDD2.19 (GND), FDD2.21 (GND), FDD2.23 (GND), FDD2.25 (GND), FDD2.M1 (GND), FDD2.M2 (GND), JP2.3, JP3.3 and 5 more in the pin evidence |
| 3 | GND | C1.2, C2.2, FDD2.15 (GND), FDD2.17 (GND), FDD2.19 (GND), FDD2.21 (GND), FDD2.23 (GND), FDD2.25 (GND), FDD2.M1 (GND), FDD2.M2 (GND), JP2.3, JP3.3 and 5 more in the pin evidence |
| 31 | GND | C1.2, C2.2, FDD2.15 (GND), FDD2.17 (GND), FDD2.19 (GND), FDD2.21 (GND), FDD2.23 (GND), FDD2.25 (GND), FDD2.M1 (GND), FDD2.M2 (GND), JP2.3, JP3.3 and 5 more in the pin evidence |
| 33 | GND | C1.2, C2.2, FDD2.15 (GND), FDD2.17 (GND), FDD2.19 (GND), FDD2.21 (GND), FDD2.23 (GND), FDD2.25 (GND), FDD2.M1 (GND), FDD2.M2 (GND), JP2.3, JP3.3 and 5 more in the pin evidence |
| 5 | GND | C1.2, C2.2, FDD2.15 (GND), FDD2.17 (GND), FDD2.19 (GND), FDD2.21 (GND), FDD2.23 (GND), FDD2.25 (GND), FDD2.M1 (GND), FDD2.M2 (GND), JP2.3, JP3.3 and 5 more in the pin evidence |
| 7 | GND | C1.2, C2.2, FDD2.15 (GND), FDD2.17 (GND), FDD2.19 (GND), FDD2.21 (GND), FDD2.23 (GND), FDD2.25 (GND), FDD2.M1 (GND), FDD2.M2 (GND), JP2.3, JP3.3 and 5 more in the pin evidence |
| 9 | GND | C1.2, C2.2, FDD2.15 (GND), FDD2.17 (GND), FDD2.19 (GND), FDD2.21 (GND), FDD2.23 (GND), FDD2.25 (GND), FDD2.M1 (GND), FDD2.M2 (GND), JP2.3, JP3.3 and 5 more in the pin evidence |
| 8 | INDEX | FDD2.2 (INDEX), R3.4 (1), U2.15 (B4) |
| 16 | MOTOR | FDD2.10 (MOTOR_ON), U1.16 (B3) |
| 34 | READY | FDD2.6 (READY), R4.1, U2.11 (B8) |
| 30 | READ_DATA | FDD2.24 (READ_DATA), R3.1, U2.12 (B7) |
| 10 | SELECT | FDD2.4 (SELECT), U1.17 (B2) |
| 32 | SIDE | FDD2.26 (SIDE_SELECT), U1.11 (B8) |
| 20 | STEP | FDD2.14 (STEP), U1.14 (B5) |
| 26 | TRACK0 | FDD2.20 (TRACK00), R3.3 (1), U2.14 (B5) |
| 22 | WRDATA | FDD2.16 (WRITE_DATA), U1.13 (B6) |
| 24 | WRGATE | FDD2.18 (WRITE_GATE), U1.12 (B7) |
| 28 | WRPROT | FDD2.22 (WRITE_PROT), R3.2 (1), U2.13 (B6) |
| 4 | unconnected-(FDD1-IN_USE-Pad4) | — |
| 12 | unconnected-(FDD1-SELECT1-Pad12) | — |
| 14 | unconnected-(FDD1-SELECT2-Pad14) | — |
| 6 | unconnected-(FDD1-SELECT3-Pad6) | — |

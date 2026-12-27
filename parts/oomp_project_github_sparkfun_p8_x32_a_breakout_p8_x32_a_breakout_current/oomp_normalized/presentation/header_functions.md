# P8 X32 A Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Digital I/O

Connect external digital inputs or outputs · Exposes BOE, GND, P0, P1, P2, P3, P4 and more · connects to U1 P8X32A-Q44

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | BOE | SJ1.2, U1.6 (BOE/) |
| 1 | GND | C1.2, C2.C (-), C3.C (-), JP1.1, JP9.CTS (5), JP9.GND (6), LED1.C, LED2.C, R5.1, SJ1.1, U1.17 (VSS), U1.27 (VSS) and 7 more in the pin evidence |
| 2 | GND | C1.2, C2.C (-), C3.C (-), JP1.1, JP9.CTS (5), JP9.GND (6), LED1.C, LED2.C, R5.1, SJ1.1, U1.17 (VSS), U1.27 (VSS) and 7 more in the pin evidence |
| 20 | P0 | U1.41 (P0) |
| 19 | P1 | U1.42 (P1) |
| 18 | P2 | U1.43 (P2) |
| 17 | P3 | U1.44 (P3) |
| 16 | P4 | U1.1 (P4) |
| 15 | P5 | U1.2 (P5) |
| 14 | P6 | U1.3 (P6) |
| 13 | P7 | U1.4 (P7) |
| 12 | P8 | U1.9 (P8) |
| 11 | P9 | U1.10 (P9) |
| 10 | P10 | U1.11 (P10) |
| 9 | P11 | U1.12 (P11) |
| 8 | P12 | U1.13 (P12) |
| 7 | P13 | U1.14 (P13) |
| 6 | P14 | U1.15 (P14) |
| 5 | P15 | R2.2, U1.16 (P15) |
| 3 | RES | C4.2, JP1.2, U1.7 (RES/) |

## JP3 · I²C access + UART serial

Exposes 3.3V, P16, P17, P18, P19, P20, P21 and more · connects to U1 P8X32A-Q44 / JP9 FTDI_BASICPTH

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 19 | 3.3V | C1.1, C2.A (+), JP9.VCC (4), R1.2, R3.2, R4.2, R6.2, U1.18 (VDD), U1.30 (VDD), U1.40 (VDD), U1.8 (VDD), U3.8 (VCC) and 1 more in the pin evidence |
| 16 | P16 | U1.19 (P16) |
| 15 | P17 | U1.20 (P17) |
| 14 | P18 | U1.21 (P18) |
| 13 | P19 | U1.22 (P19) |
| 12 | P20 | U1.23 (P20) |
| 11 | P21 | U1.24 (P21) |
| 10 | P22 | U1.25 (P22) |
| 9 | P23 | U1.26 (P23) |
| 8 | P24 | U1.31 (P24) |
| 7 | P25 | U1.32 (P25) |
| 6 | P26 | U1.33 (P26) |
| 5 | P27 | U1.34 (P27) |
| 1 | RX | JP1.3, JP9.TXO (3), U1.38 (P31) |
| 4 | SCL | R6.1, U1.35 (P28), U3.6 (SCL) |
| 3 | SDA | R3.1, U1.36 (P29), U3.5 (SDA) |
| 2 | TX | JP1.4, JP9.RXI (2), U1.37 (P30) |
| 20 | VCC | C3.A (+), U4.3 (IN) |
| 17 | XI | U1.28 (XI), Y1.2 |
| 18 | XO | U1.29 (XO), Y1.1 |

## JP1 · UART serial

Connect serial transmit and receive lines · Exposes GND, RES, RX, TX · connects to U1 P8X32A-Q44 / JP9 FTDI_BASICPTH

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.C (-), C3.C (-), JP2.1, JP2.2, JP9.CTS (5), JP9.GND (6), LED1.C, LED2.C, R5.1, SJ1.1, U1.17 (VSS) and 8 more in the pin evidence |
| 2 | RES | C4.2, JP2.3, U1.7 (RES/) |
| 3 | RX | JP3.1, JP9.TXO (3), U1.38 (P31) |
| 4 | TX | JP3.2, JP9.RXI (2), U1.37 (P30) |

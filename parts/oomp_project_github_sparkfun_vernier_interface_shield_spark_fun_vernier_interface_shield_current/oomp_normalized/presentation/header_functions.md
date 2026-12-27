# Spark Fun Vernier Interface Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Arduino multiplexer control

MUX_A0 and MUX_A1 accompany digital I/O and ground. SCL, SDA and AREF have no peers.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 12 | JP10.1, S4.1 |
| 6 | 13 | JP10.2, LED1.A |
| 8 | AREF | — |
| 1 | D2_IO2 | JP8.3, R18.2, U1.11 (X3) |
| 2 | D2_IO3 | JP8.6 |
| 7 | GND | C1.2, C2.2, JP3.2, JP3.3, JP5.2, JP6.2, JP7.5, JP8.5, JP9.2, JP9.3, JP10.3, R1.1 and 10 more in the pin evidence |
| 3 | MUX_A0 | U1.10 (A) |
| 4 | MUX_A1 | U1.9 (B) |
| 10 | SCL | — |
| 9 | SDA | — |

## JP11 · Host breakout

0 and 1 reach JP2.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 0 | JP2.1 |
| 1 | 1 | JP2.2 |

## JP10 · Digital I/O

12 reaches S4 and 13 reaches LED1.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 12 | JP1.5, S4.1 |
| 2 | 13 | JP1.6, LED1.A |
| 3 | GND | C1.2, C2.2, JP1.7, JP3.2, JP3.3, JP5.2, JP6.2, JP7.5, JP8.5, JP9.2, JP9.3, R1.1 and 10 more in the pin evidence |

## JP9 · Power rails

Shared contacts on 5V, GND.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | C1.1, C2.1, JP3.4, JP5.5, JP6.5, JP7.4, JP8.4, R6.2, R12.2, R13.1, R14.1, R15.1 and 6 more in the pin evidence |
| 2 | GND | C1.2, C2.2, JP1.7, JP3.2, JP3.3, JP5.2, JP6.2, JP7.5, JP8.5, JP10.3, R1.1, R3.1 and 9 more in the pin evidence |
| 3 | GND | C1.2, C2.2, JP1.7, JP3.2, JP3.3, JP5.2, JP6.2, JP7.5, JP8.5, JP10.3, R1.1, R3.1 and 9 more in the pin evidence |

## JP12 · Sensor channels

A1/A3 reach U2, A4/A5 reach U1 and AS1_AN2 and AS2_AN2 pass directly.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | A1 | JP4.5, R5.2, U2.1 (OUT1) |
| 3 | A3 | JP4.3, R11.2, U2.7 (OUT2) |
| 2 | A4 | JP4.2, U1.3 (Y) |
| 1 | A5 | JP4.1, U1.13 (X) |
| 6 | AS1_AN2 | JP4.6, JP5.6 |
| 4 | AS2_AN2 | JP4.4, JP6.6 |

## JP2 · Digital I/O

The D1 and D2 I/O lines accompany shared contacts 0 and 1.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 0 | JP11.2 |
| 2 | 1 | JP11.1 |
| 3 | D1_IO0 | JP7.1 |
| 4 | D1_IO1 | JP7.2, U1.2 (Y2) |
| 5 | D1_IO2 | JP7.3, R17.2, U1.15 (X2) |
| 6 | D1_IO3 | JP7.6 |
| 7 | D2_IO0 | JP8.1 |
| 8 | D2_IO1 | JP8.2, U1.4 (Y3) |

## JP3 · Power and control

IOREF, RESET, VIN and rails reach JP1.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | — |
| 4 | 5V | C1.1, C2.1, JP5.5, JP6.5, JP7.4, JP8.4, JP9.1, R6.2, R12.2, R13.1, R14.1, R15.1 and 6 more in the pin evidence |
| 2 | GND | C1.2, C2.2, JP1.7, JP5.2, JP6.2, JP7.5, JP8.5, JP9.2, JP9.3, JP10.3, R1.1, R3.1 and 9 more in the pin evidence |
| 3 | GND | C1.2, C2.2, JP1.7, JP5.2, JP6.2, JP7.5, JP8.5, JP9.2, JP9.3, JP10.3, R1.1, R3.1 and 9 more in the pin evidence |
| 7 | IOREF | — |
| 6 | RESET | R20.1, S3.3 (2) |
| 1 | VIN | — |
| 8 | unconnected-(JP3-Pad8) | — |

## JP4 · Sensor channels

A1/A3 reach U2, A4/A5 reach U1 and AS1_AN2 and AS2_AN2 pass directly.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | A1 | JP12.5, R5.2, U2.1 (OUT1) |
| 3 | A3 | JP12.3, R11.2, U2.7 (OUT2) |
| 2 | A4 | JP12.2, U1.3 (Y) |
| 1 | A5 | JP12.1, U1.13 (X) |
| 6 | AS1_AN2 | JP5.6, JP12.6 |
| 4 | AS2_AN2 | JP6.6, JP12.4 |

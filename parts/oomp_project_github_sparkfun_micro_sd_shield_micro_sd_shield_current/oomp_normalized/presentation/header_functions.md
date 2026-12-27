# micro SD Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U2 · Arduino storage bus

MISO, MOSI, SCK and CS carry card traffic alongside digital I/O and power.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3V | C1.1, C2.1, C3.1, JP7.4, LED1.A, U1.4 (VCC), U3.1 (VCC) |
| 5V | 5V | J1.2, JP7.5 |
| A0 | A0 | JP6.1 |
| A1 | A1 | JP6.2 |
| A2 | A2 | JP6.3 |
| A3 | A3 | JP6.4 |
| A4 | A4 | JP6.5, SJ1.2 |
| A5 | A5 | JP6.6, SJ2.2 |
| AREF | AREF | JP5.8 |
| D8 | CS | JP5.1, U3.3 (1A) |
| D2 | D2 | JP4.3 |
| D3 | D3 | JP4.4 |
| D4 | D4 | JP4.5 |
| D5 | D5 | JP4.6 |
| D6 | D6 | JP4.7 |
| D7 | D7 | JP4.8 |
| D9 | D9 | JP5.2 |
| D10 | D10 | JP5.3 |
| GND@0 | GND | C1.2, C2.2, C3.2, J1.6, JP5.7, JP7.6, JP7.7, R1.1, S1.1, S1.2, U1.6 (GND), U1.CD1 (SHIELD) and 4 more in the pin evidence |
| GND@1 | GND | C1.2, C2.2, C3.2, J1.6, JP5.7, JP7.6, JP7.7, R1.1, S1.1, S1.2, U1.6 (GND), U1.CD1 (SHIELD) and 4 more in the pin evidence |
| GND@2 | GND | C1.2, C2.2, C3.2, J1.6, JP5.7, JP7.6, JP7.7, R1.1, S1.1, S1.2, U1.6 (GND), U1.CD1 (SHIELD) and 4 more in the pin evidence |
| IOREF | IOREF | JP7.2 |
| D12 | MISO | J1.1, JP5.5, U1.7 (DO) |
| D11 | MOSI | J1.4, JP5.4, U3.5 (2A) |
| RES | RES | J1.5, JP7.3, S1.3, S1.4 |
| RX | RX | JP4.1 |
| D13 | SCK | J1.3, JP5.6, U3.7 (3A) |
| SCL | SCL | JP5.10, SJ2.1 |
| SDA | SDA | JP5.9, SJ1.1 |
| TX | TX | JP4.2 |
| VIN | VIN | JP7.8 |

## JP6 · Host breakout

A0–5 reach the host. Check the shared pin labels before bus use.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | U2.A0 |
| 2 | A1 | U2.A1 |
| 3 | A2 | U2.A2 |
| 4 | A3 | U2.A3 |
| 5 | A4 | SJ1.2, U2.A4 |
| 6 | A5 | SJ2.2, U2.A5 |

## JP4 · Host serial row

RX and TX share D2–7.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D2 | U2.D2 |
| 4 | D3 | U2.D3 (*D3) |
| 5 | D4 | U2.D4 |
| 6 | D5 | U2.D5 (*D5) |
| 7 | D6 | U2.D6 (*D6) |
| 8 | D7 | U2.D7 |
| 1 | RX | U2.RX |
| 2 | TX | U2.TX |

## JP7 · Power and control

VIN, IOREF, RES and supply contacts reach the host.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C1.1, C2.1, C3.1, LED1.A, U1.4 (VCC), U2.3.3V, U3.1 (VCC) |
| 5 | 5V | J1.2, U2.5V |
| 6 | GND | C1.2, C2.2, C3.2, J1.6, JP5.7, R1.1, S1.1, S1.2, U1.6 (GND), U1.CD1 (SHIELD), U1.CD2 (SHIELD), U1.GND1 (SHIELD) and 5 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.2, J1.6, JP5.7, R1.1, S1.1, S1.2, U1.6 (GND), U1.CD1 (SHIELD), U1.CD2 (SHIELD), U1.GND1 (SHIELD) and 5 more in the pin evidence |
| 2 | IOREF | U2.IOREF |
| 1 | NC | — |
| 3 | RES | J1.5, S1.3, S1.4, U2.RES |
| 8 | VIN | U2.VIN |

## JP5 · Card and host buses

SCK, MOSI, MISO and CS serve the card. SCL and SDA also reach this row.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | AREF | U2.AREF |
| 1 | CS | U2.D8, U3.3 (1A) |
| 2 | D9 | U2.D9 (*D9) |
| 3 | D10 | U2.D10 (*D10) |
| 7 | GND | C1.2, C2.2, C3.2, J1.6, JP7.6, JP7.7, R1.1, S1.1, S1.2, U1.6 (GND), U1.CD1 (SHIELD), U1.CD2 (SHIELD) and 6 more in the pin evidence |
| 5 | MISO | J1.1, U1.7 (DO), U2.D12 |
| 4 | MOSI | J1.4, U2.D11 (*D11), U3.5 (2A) |
| 6 | SCK | J1.3, U2.D13, U3.7 (3A) |
| 10 | SCL | SJ2.1, U2.SCL |
| 9 | SDA | SJ1.1, U2.SDA |

## J1 · Serial programming

MISO, MOSI and SCK share the programming rows with reset, supply and ground.

[Highlight B15](functional_blocks.html#B15) · Physical role `programming/debug_port`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | JP7.5, U2.5V |
| 6 | GND | C1.2, C2.2, C3.2, JP5.7, JP7.6, JP7.7, R1.1, S1.1, S1.2, U1.6 (GND), U1.CD1 (SHIELD), U1.CD2 (SHIELD) and 6 more in the pin evidence |
| 1 | MISO | JP5.5, U1.7 (DO), U2.D12 |
| 4 | MOSI | JP5.4, U2.D11 (*D11), U3.5 (2A) |
| 5 | RES | JP7.3, S1.3, S1.4, U2.RES |
| 3 | SCK | JP5.6, U2.D13, U3.7 (3A) |

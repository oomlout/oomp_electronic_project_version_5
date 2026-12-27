# Spark Fun Photon Weather Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

SCL/SDA share both sensors.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C1.1, C2.1, C5.1, C7.1, C8.1, C14.A (+), D5.C, D7.C, D9.C, JP2.3, JP4.4, R1.1 and 7 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C5.2, C6.2, C7.2, C8.2, C13.C (-), C14.C (-), D6.A, D8.A, D10.A, JP2.1 and 16 more in the pin evidence |
| 1 | SCL | JP9.14 ((SCL)D1), JP9.D1 ((SCL)D1), R3.1, U2.SCK, U3.8 (SCL) |
| 2 | SDA | JP9.13 ((SDA)D0), JP9.D0 ((SDA)D0), R2.1, U2.DATA, U3.7 (SDA) |

## JP4 · Serial access

RXI and TXO reach the Photon.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C1.1, C2.1, C5.1, C7.1, C8.1, C14.A (+), D5.C, D7.C, D9.C, JP1.3, JP2.3, R1.1 and 7 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C5.2, C6.2, C7.2, C8.2, C13.C (-), C14.C (-), D6.A, D8.A, D10.A, JP1.4 and 16 more in the pin evidence |
| 2 | RXI | JP9.4 (RX), JP9.RX |
| 1 | TXO | JP9.3 (TX), JP9.TX |

## JP3 · Moisture input

SOIL_MOIST and SOIL_MOIST_POWER share a ground contact.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C5.2, C6.2, C7.2, C8.2, C13.C (-), C14.C (-), D6.A, D8.A, D10.A, JP1.4 and 16 more in the pin evidence |
| 2 | SOIL_MOIST | JP9.11 (A1), JP9.A1 |
| 3 | SOIL_MOIST_POWER | JP9.18 ((JTAG_TDI)D5), JP9.D5 ((JTAG_TDI)D5) |

## JP2 · Control contacts

SOIL_TEMP has a 3.3V pull-up via R1.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C1.1, C2.1, C5.1, C7.1, C8.1, C14.A (+), D5.C, D7.C, D9.C, JP1.3, JP4.4, R1.1 and 7 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C5.2, C6.2, C7.2, C8.2, C13.C (-), C14.C (-), D6.A, D8.A, D10.A, JP1.4 and 16 more in the pin evidence |
| 2 | SOIL_TEMP | JP9.17 ((JTAG_TDO)D4), JP9.D4 ((JTAG_TDO)D4), R1.2 |

## JP9 · Photon weather sensors

SCL, SDA, RXI and TXO accompany rain, wind and soil sensor signals.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/host/photon`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C5.2, C6.2, C7.2, C8.2, C13.C (-), C14.C (-), D6.A, D8.A, D10.A, JP1.4 and 13 more in the pin evidence |
| 21 | GND | C1.2, C2.2, C5.2, C6.2, C7.2, C8.2, C13.C (-), C14.C (-), D6.A, D8.A, D10.A, JP1.4 and 13 more in the pin evidence |
| GND@0 | GND | C1.2, C2.2, C5.2, C6.2, C7.2, C8.2, C13.C (-), C14.C (-), D6.A, D8.A, D10.A, JP1.4 and 13 more in the pin evidence |
| GND@2 | GND | C1.2, C2.2, C5.2, C6.2, C7.2, C8.2, C13.C (-), C14.C (-), D6.A, D8.A, D10.A, JP1.4 and 13 more in the pin evidence |
| 19 | — | — |
| D6 | — | — |
| 20 | — | — |
| D7 | — | — |
| 24 | N$7 | SJ3.1 |
| 3V3 | N$7 | SJ3.1 |
| 10 | — | — |
| A2 | — | — |
| 9 | — | — |
| A3 | — | — |
| 8 | — | — |
| A4 | — | — |
| 7 | — | — |
| A5 | — | — |
| 6 | — | — |
| DAC | — | — |
| 22 | — | — |
| VBAT | — | — |
| 5 | — | — |
| WKP | — | — |
| 23 | — | — |
| RST | — | — |
| 1 | PHOTON_VIN | SJ2.1 |
| VIN | PHOTON_VIN | SJ2.1 |
| 15 | RAIN | D5.A, D6.C, R11.1 |
| D2 | RAIN | D5.A, D6.C, R11.1 |
| 4 | RXI | JP4.2 |
| RX | RXI | JP4.2 |
| 14 | SCL | JP1.1, R3.1, U2.SCK, U3.8 (SCL) |
| D1 | SCL | JP1.1, R3.1, U2.SCK, U3.8 (SCL) |
| 13 | SDA | JP1.2, R2.1, U2.DATA, U3.7 (SDA) |
| D0 | SDA | JP1.2, R2.1, U2.DATA, U3.7 (SDA) |
| 11 | SOIL_MOIST | JP3.2 |
| A1 | SOIL_MOIST | JP3.2 |
| 18 | SOIL_MOIST_POWER | JP3.3 |
| D5 | SOIL_MOIST_POWER | JP3.3 |
| 17 | SOIL_TEMP | JP2.2, R1.2 |
| D4 | SOIL_TEMP | JP2.2, R1.2 |
| 3 | TXO | JP4.1 |
| TX | TXO | JP4.1 |
| 12 | WDIR | D7.A, D8.C, R13.1, R17.2 |
| A0 | WDIR | D7.A, D8.C, R13.1, R17.2 |
| 16 | WSPEED | D9.A, D10.C, R14.1 |
| D3 | WSPEED | D9.A, D10.C, R14.1 |

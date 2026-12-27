# ESP32 GPS Motion Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · Serial access

GPS_RX/TX reach B1.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | B1.36 (3V3), B1.5 (3V3), C4.1, C5.1, C8.1, J1.5, J2.VCC, J3.16, J6.3 (1), R2.2, R3.2, R4.2 and 12 more in the pin evidence |
| 3 | GND | B1.1 (GND), B1.21 (GND), B1.37 (GND), B1.4 (GND), B1.40 (GND), C4.2, C5.2, C6.2, C7.2, C8.2, D1.C, J1.1 and 15 more in the pin evidence |
| 1 | GPS_RX | B1.34 (17), J3.14 |
| 2 | GPS_TX | B1.35 (16), J3.15, J6.1 (3) |

## J1 · Host controls

GPS_LED, SD_CD and SD_CS reach B1.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | B1.36 (3V3), B1.5 (3V3), C4.1, C5.1, C8.1, J2.VCC, J3.16, J4.4, J6.3 (1), R2.2, R3.2, R4.2 and 12 more in the pin evidence |
| 1 | GND | B1.1 (GND), B1.21 (GND), B1.37 (GND), B1.4 (GND), B1.40 (GND), C4.2, C5.2, C6.2, C7.2, C8.2, D1.C, J2.GND and 14 more in the pin evidence |
| 4 | GND | B1.1 (GND), B1.21 (GND), B1.37 (GND), B1.4 (GND), B1.40 (GND), C4.2, C5.2, C6.2, C7.2, C8.2, D1.C, J2.GND and 14 more in the pin evidence |
| 7 | GPS_LED | B1.7 (13), R1.2 |
| 8 | Net-(B1-12) | B1.8 (12) |
| 9 | Net-(B1-14) | B1.9 (14) |
| 12 | Net-(B1-25) | B1.12 (25) |
| 11 | Net-(B1-26) | B1.11 (26) |
| 10 | Net-(B1-27) | B1.10 (27) |
| 16 | Net-(B1-32) | B1.16 (32) |
| 14 | Net-(B1-34) | B1.14 (34) |
| 13 | Net-(B1-35) | B1.13 (35) |
| 20 | Net-(B1-36) | B1.20 (36) |
| 19 | Net-(B1-37) | B1.19 (37) |
| 17 | Net-(B1-39) | B1.17 (39) |
| 6 | Net-(B1-~{RST}) | B1.6 (~{RST}) |
| 18 | SD_CD | B1.18 (38), J2.CD2, R5.1 |
| 15 | SD_CS | B1.15 (33), J2.CS (~{CS}), R2.1 |
| 2 | VUSB_B | B1.2 (VUSB) |
| 3 | V_BATT_B | B1.3 (VBAT) |

## J3 · Host buses

GPS serial, SCL/SDA and SD_DI/DO/SCK share the row.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 16 | 3.3V | B1.36 (3V3), B1.5 (3V3), C4.1, C5.1, C8.1, J1.5, J2.VCC, J4.4, J6.3 (1), R2.2, R3.2, R4.2 and 12 more in the pin evidence |
| 1 | GND | B1.1 (GND), B1.21 (GND), B1.37 (GND), B1.4 (GND), B1.40 (GND), C4.2, C5.2, C6.2, C7.2, C8.2, D1.C, J1.1 and 13 more in the pin evidence |
| 17 | GND | B1.1 (GND), B1.21 (GND), B1.37 (GND), B1.4 (GND), B1.40 (GND), C4.2, C5.2, C6.2, C7.2, C8.2, D1.C, J1.1 and 13 more in the pin evidence |
| 20 | GND | B1.1 (GND), B1.21 (GND), B1.37 (GND), B1.4 (GND), B1.40 (GND), C4.2, C5.2, C6.2, C7.2, C8.2, D1.C, J1.1 and 13 more in the pin evidence |
| 14 | GPS_RX | B1.34 (17), J4.1 |
| 15 | GPS_TX | B1.35 (16), J4.2, J6.1 (3) |
| 12 | Net-(B1-0) | B1.32 (0) |
| 11 | Net-(B1-2) | B1.31 (2) |
| 13 | Net-(B1-4) | B1.33 (4) |
| 9 | Net-(B1-5) | B1.29 (5) |
| 10 | Net-(B1-15) | B1.30 (15) |
| 4 | Net-(B1-RX) | B1.24 (RX) |
| 3 | Net-(B1-TX) | B1.23 (TX) |
| 5 | SCL | B1.25 (22), R14.1, U1.2 (SCL/SPC) |
| 2 | SDA | B1.22 (21), R13.1, U1.4 (SDA/SDI/SDO) |
| 7 | SD_DI | B1.27 (23), J2.DI |
| 6 | SD_DO | B1.26 (19), J2.DO, R4.1 |
| 8 | SD_SCK | B1.28 (18), J2.SCLK (SCK) |
| 19 | VUSB | B1.39 (VUSB) |
| 18 | V_BATT | B1.38 (VBAT) |

## B1 · ESP32 sensor, GPS and card I/O

SCL and SDA share the rows with GPS_RX, GPS_TX, SD_CS, SD_CD, SD_SCK, SD_DI and SD_DO.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/host/esp32`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 36 | 3.3V | C4.1, C5.1, C8.1, J1.5, J2.VCC, J3.16, J4.4, J6.3 (1), R2.2, R3.2, R4.2, R5.2 and 11 more in the pin evidence |
| 5 | 3.3V | C4.1, C5.1, C8.1, J1.5, J2.VCC, J3.16, J4.4, J6.3 (1), R2.2, R3.2, R4.2, R5.2 and 11 more in the pin evidence |
| 1 | GND | C4.2, C5.2, C6.2, C7.2, C8.2, D1.C, J1.1, J1.4, J2.GND, J2.GND1 (SHIELD), J2.GND3 (SHIELD), J3.1 and 11 more in the pin evidence |
| 21 | GND | C4.2, C5.2, C6.2, C7.2, C8.2, D1.C, J1.1, J1.4, J2.GND, J2.GND1 (SHIELD), J2.GND3 (SHIELD), J3.1 and 11 more in the pin evidence |
| 37 | GND | C4.2, C5.2, C6.2, C7.2, C8.2, D1.C, J1.1, J1.4, J2.GND, J2.GND1 (SHIELD), J2.GND3 (SHIELD), J3.1 and 11 more in the pin evidence |
| 4 | GND | C4.2, C5.2, C6.2, C7.2, C8.2, D1.C, J1.1, J1.4, J2.GND, J2.GND1 (SHIELD), J2.GND3 (SHIELD), J3.1 and 11 more in the pin evidence |
| 40 | GND | C4.2, C5.2, C6.2, C7.2, C8.2, D1.C, J1.1, J1.4, J2.GND, J2.GND1 (SHIELD), J2.GND3 (SHIELD), J3.1 and 11 more in the pin evidence |
| 7 | GPS_LED | J1.7, R1.2 |
| 34 | GPS_RX | J3.14, J4.1 |
| 35 | GPS_TX | J3.15, J4.2, J6.1 (3) |
| 32 | Net-(B1-0) | J3.12 |
| 31 | Net-(B1-2) | J3.11 |
| 33 | Net-(B1-4) | J3.13 |
| 29 | Net-(B1-5) | J3.9 |
| 8 | Net-(B1-12) | J1.8 |
| 9 | Net-(B1-14) | J1.9 |
| 30 | Net-(B1-15) | J3.10 |
| 12 | Net-(B1-25) | J1.12 |
| 11 | Net-(B1-26) | J1.11 |
| 10 | Net-(B1-27) | J1.10 |
| 16 | Net-(B1-32) | J1.16 |
| 14 | Net-(B1-34) | J1.14 |
| 13 | Net-(B1-35) | J1.13 |
| 20 | Net-(B1-36) | J1.20 |
| 19 | Net-(B1-37) | J1.19 |
| 17 | Net-(B1-39) | J1.17 |
| 24 | Net-(B1-RX) | J3.4 |
| 23 | Net-(B1-TX) | J3.3 |
| 6 | Net-(B1-~{RST}) | J1.6 |
| 25 | SCL | J3.5, R14.1, U1.2 (SCL/SPC) |
| 22 | SDA | J3.2, R13.1, U1.4 (SDA/SDI/SDO) |
| 18 | SD_CD | J1.18, J2.CD2, R5.1 |
| 15 | SD_CS | J1.15, J2.CS (~{CS}), R2.1 |
| 27 | SD_DI | J2.DI, J3.7 |
| 26 | SD_DO | J2.DO, J3.6, R4.1 |
| 28 | SD_SCK | J2.SCLK (SCK), J3.8 |
| 39 | VUSB | J3.19 |
| 2 | VUSB_B | J1.2 |
| 38 | V_BATT | J3.18 |
| 3 | V_BATT_B | J1.3 |

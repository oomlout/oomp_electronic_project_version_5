# ESP32 Thing Plus · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Thing Plus I/O

SCL and SDA also reach J3. Numbered I/O, EN, V_BATT and V_USB share this row.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 12 | U2.14 (IO12) |
| 4 | 13 | R4.1, U2.16 (IO13) |
| 10 | 14 | U2.13 (IO14) |
| 8 | 15 | U2.23 (IO15) |
| 6 | 27 | U2.12 (IO27) |
| 9 | 32 | U2.8 (IO32) |
| 7 | 33 | U2.9 (IO33) |
| 2 | EN | R8.2, U3.3 (EN) |
| 11 | SCL | J3.4, U2.36 (IO22) |
| 12 | SDA | J3.3, U2.37 (IO23) |
| 1 | V_BATT | C6.1, JP2.2 (1), Q1.3 (D), U1.3 (VBAT) |
| 3 | V_USB | C19.1, D2.A, J5.VBUS, Q1.1 (G), R3.1, R5.1, R7.2, U1.4 (VIN) |

## J4 · Thing Plus SPI

A0 to A5, CHIP_PU, MISO, MOSI and SCK with GPIO16, 17 and 21.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C10.1, J3.2, R1.1, R2.2, U2.2 (3V3), U3.5 (OUT), U4.5 (VIO), U4.6 (VDD) |
| 14 | 16 | U2.27 (IO16) |
| 15 | 17 | U2.28 (IO17) |
| 16 | 21 | U2.33 (IO21) |
| 5 | A0 | U2.11 (IO26) |
| 6 | A1 | U2.10 (IO25) |
| 7 | A2 | U2.6 (IO34) |
| 8 | A3 | U2.5 (SENSOR_VN) |
| 9 | A4 | U2.4 (SENSOR_VP) |
| 10 | A5 | U2.26 (IO4) |
| 1 | CHIP_PU | Q2.3 (C), R2.1, S1.4, U2.3 (EN) |
| 4 | GND | C1.2, C6.2, C7.2, C10.2, C19.2, D3.C, J3.1, J5.GND, JP2.1 (2), R6.1, R7.1, S1.1 and 9 more in the pin evidence |
| 13 | MISO | U2.31 (IO19) |
| 12 | MOSI | U2.30 (IO18) |
| 11 | SCK | U2.29 (IO5) |
| 3 | unconnected-(J4-Pad3) | — |

# ESP32 Thing Plus UFL · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Thing Plus I/O

SCL and SDA also reach J3. Numbered I/O, EN, V_BATT and V_USB share this row.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 12 | U5.14 (SDI_H/IO12) |
| 4 | 13 | R4.1, U5.16 (SDO_H/IO13) |
| 10 | 14 | U5.13 (SCK_H/IO14) |
| 8 | 15 | U5.23 (CS0_H/IO15) |
| 6 | 27 | U5.12 (IO27) |
| 9 | 32 | U5.8 (XTAL_P/IO32) |
| 7 | 33 | U5.9 (XTAL_N/IO33) |
| 2 | EN | R8.2, U3.3 (EN) |
| 11 | SCL | J3.4, U5.36 (IO22) |
| 12 | SDA | J3.3, U5.37 (SDO_V/IO23) |
| 1 | V_BATT | C6.1, JP2.2 (1), Q1.3 (D), U1.3 (VBAT) |
| 3 | V_USB | C19.1, D2.A, J5.VBUS, Q1.1 (G), R3.1, R5.2, R7.2, U1.4 (VIN) |

## J4 · Thing Plus SPI

A0 to A5, CHIP_PU, CIPO, COPI and SCK with GPIO16, 17 and 21.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, C3.1, C10.1, J3.2, R1.1, R2.2, U3.5 (OUT), U4.5 (VIO), U4.6 (VDD), U4.7 (VREGIN), U5.2 (3V3) |
| 14 | 16 | U5.27 (IO16) |
| 15 | 17 | U5.28 (IO17) |
| 16 | 21 | U5.33 (IO21) |
| 5 | A0 | U5.11 (IO26) |
| 6 | A1 | U5.10 (IO25) |
| 7 | A2 | U5.6 (IO34) |
| 8 | A3 | U5.5 (SENSOR_VN/I39) |
| 9 | A4 | U5.4 (SENSOR_VP/I36) |
| 10 | A5 | U5.26 (IO4) |
| 1 | CHIP_PU | Q2.3 (C), R2.1, S1.4, U5.3 (EN) |
| 13 | CIPO | U5.31 (SDI_V/IO19) |
| 12 | COPI | U5.30 (SCK_V/IO18) |
| 4 | GND | C1.2, C2.2, C3.2, C6.2, C7.2, C10.2, C19.2, D3.C, J3.1, J5.GND, JP2.1 (2), R6.1 and 20 more in the pin evidence |
| 11 | SCK | U5.29 (CS0_V/IO5) |
| 3 | unconnected-(J4-Pad3) | — |

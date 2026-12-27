# ESP32 S2 Thing Plus · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Thing Plus I/O

SCL and SDA also reach J3. Numbered I/O, EN, V_BATT and V_USB share this row.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | 4 | U1.7 (IO4) |
| 9 | 6 | U1.9 (IO6) |
| 8 | 8 | U1.11 (IO8) |
| 7 | 10 | U1.13 (IO10) |
| 6 | 11 | U1.14 (IO11) |
| 5 | 12 | U1.15 (IO12) |
| 4 | 13 | R4.1, U1.16 (IO13) |
| 2 | EN | R8.2, U3.3 (EN) |
| 11 | SCL | J3.4, U1.5 (IO2) |
| 12 | SDA | J3.3, U1.4 (IO1) |
| 1 | V_BATT | C6.1, JP2.2 (1), Q1.3 (D), U4.3 (VBAT) |
| 3 | V_USB | C19.1, D2.A, J5.VBUS1 (VBUS), J5.VBUS2 (VBUS), Q1.1 (G), R3.1, R5.2, R7.2, U4.4 (VIN) |

## J7 · Serial 0

RX0 and TX0 with 21, 26, 38, 41/MTDI, 45 and 46.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 21 | U1.24 (IO21) |
| 4 | 26 | U1.25 (SPICS1/IO26) |
| 8 | 38 | U1.32 (IO38) |
| 7 | 41/MTDI | J6.8 (NC/TDI), TP2.P$1 (1), U1.35 (MTDI/IO41) |
| 3 | 45 | U1.39 (STRAP/IO45) |
| 1 | 46 | U1.40 (STRAP/IO46) |
| 5 | RX0 | U1.38 (U0RXD), U2.21 (TXD) |
| 6 | TX0 | U1.37 (U0TXD), U2.20 (RXD) |

## J4 · Thing Plus SPI

A0 to A5, CHIP_PU, CIPO, COPI and SCK with 33/RX1, 34/TX1 and GPIO3.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 16 | 3 | U1.6 (IO3) |
| 2 | 3.3V | C1.1, C2.1, C3.1, C10.1, J3.2, J6.1 (VCC), R1.1, R2.1, R10.2, R14.2, U1.2 (3V3), U2.5 (VIO) and 4 more in the pin evidence |
| 14 | 33/RX1 | U1.27 (IO33) |
| 15 | 34/TX1 | U1.28 (IO34) |
| 5 | A0 | U1.20 (DAC_1/IO17) |
| 6 | A1 | GPIO18PU0.1, U1.21 (DAC_2/IO18) |
| 7 | A2 | U1.17 (IO14) |
| 8 | A3 | U1.12 (IO9) |
| 9 | A4 | U1.10 (IO7) |
| 10 | A5 | U1.8 (IO5) |
| 1 | CHIP_PU | C8.1, J6.10 (~{RESET}), Q2.3 (C), R10.1, S1.4, U1.41 (EN) |
| 13 | CIPO | U1.31 (IO37) |
| 12 | COPI | U1.29 (IO35) |
| 4 | GND | C1.2, C2.2, C3.2, C4.1, C5.1, C6.2, C7.2, C8.2, C10.2, C19.2, D3.C, J3.1 and 34 more in the pin evidence |
| 11 | SCK | U1.30 (IO36) |
| 3 | unconnected-(J4-Pad3) | — |

## J6 · JTAG debug

MTCK, MTDO, MTMS, 41/MTDI and CHIP_PU reach U1 with 3.3V and ground.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C2.1, C3.1, C10.1, J3.2, J4.2, R1.1, R2.1, R10.2, R14.2, U1.2 (3V3), U2.5 (VIO) and 4 more in the pin evidence |
| 8 | 41/MTDI | J7.7, TP2.P$1 (1), U1.35 (MTDI/IO41) |
| 10 | CHIP_PU | C8.1, J4.1, Q2.3 (C), R10.1, S1.4, U1.41 (EN) |
| 3 | GND | C1.2, C2.2, C3.2, C4.1, C5.1, C6.2, C7.2, C8.2, C10.2, C19.2, D3.C, J3.1 and 31 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.1, C5.1, C6.2, C7.2, C8.2, C10.2, C19.2, D3.C, J3.1 and 31 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C3.2, C4.1, C5.1, C6.2, C7.2, C8.2, C10.2, C19.2, D3.C, J3.1 and 31 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.1, C5.1, C6.2, C7.2, C8.2, C10.2, C19.2, D3.C, J3.1 and 31 more in the pin evidence |
| 4 | MTCK | TP4.P$1 (1), U1.33 (MTCK/IO39) |
| 6 | MTDO | TP3.P$1 (1), U1.34 (MTDO/IO40) |
| 2 | MTMS | TP5.P$1 (1), U1.36 (MTMS/IO42) |

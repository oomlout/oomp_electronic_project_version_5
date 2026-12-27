# Spark Fun GPS ZED F9 K · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J6 · Timing and I2C

SCL/CLK and SDA/CS share J5. INT, PPS and TX_READY are separate. Check reset and safe boot.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | 3.3V | C1.1, C2.1, C5.1, C6.1, C7.1, C10.1, D4.A, D8.A, I2C0.2, J3.2, J4.2, J5.3 and 10 more in the pin evidence |
| 9 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D1.1 (A) and 85 more in the pin evidence |
| 2 | INT | R8.P4 (1) |
| 1 | PPS | D5.A, R12.2 |
| 6 | SCL/CLK | J3.4, J4.4, J5.7, R9.P4 (1), R16.1 |
| 7 | SDA/~{CS} | J3.3, J4.3, J5.4, R9.P3 (1), R23.1 |
| 5 | TX_READY | R8.P1 (1) |
| 4 | ~{RESET} | R8.P2 (1) |
| 3 | ~{SAFEBOOT} | R8.P3 (1) |

## J5 · Mode select I/O

RXI and TXO share SPI data. SCL/CLK and SDA/CS are mode dependent. DIR+ and WT+ feed the wheel interface.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C1.1, C2.1, C5.1, C6.1, C7.1, C10.1, D4.A, D8.A, I2C0.2, J3.2, J4.2, J6.8 and 10 more in the pin evidence |
| 9 | DIR+ | R1.1 |
| 1 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D1.1 (A) and 83 more in the pin evidence |
| 10 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D1.1 (A) and 83 more in the pin evidence |
| 8 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D1.1 (A) and 83 more in the pin evidence |
| 5 | RXI/COPI | R9.P2 (1) |
| 7 | SCL/CLK | J3.4, J4.4, J6.6, R9.P4 (1), R16.1 |
| 4 | SDA/~{CS} | J3.3, J4.3, J6.7, R9.P3 (1), R23.1 |
| 6 | TXO/CIPO | R9.P1 (1) |
| 2 | VIN | C9.1, D3.5, J2.VBUS1 (VBUS), J2.VBUS2 (VBUS), U5.1 (IN), U5.3 (EN) |
| 11 | WT+ | R2.1 |

## J7 · Second UART

GND to U1. RXI2 to R10. TXO2 to R10.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, D1.1 (A) and 85 more in the pin evidence |
| 3 | RXI2 | R10.P7 (2) |
| 2 | TXO2 | R10.P8 (2) |
| 1 | unconnected-(J7-Pad1) | — |
| 4 | unconnected-(J7-Pad4) | — |
| 5 | unconnected-(J7-Pad5) | — |

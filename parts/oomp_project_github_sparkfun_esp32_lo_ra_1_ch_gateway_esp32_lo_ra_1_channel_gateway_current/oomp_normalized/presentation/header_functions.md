# ESP32 Lo Ra 1 Channel Gateway · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J5 · I²C access + UART serial

Exposes GND, IO4, IO5, IO18, IO19, IO23, RXI and more · connects to U2 ESP-WROOM-32NARROW / U3 CH340C

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, D2.C, J1.GND, J2.1 (GND), J2.2 (GND), J4.8 and 15 more in the pin evidence |
| 3 | IO4 | U2.26 (IO4) |
| 4 | IO5 | U2.29 (CS0_V/IO5) |
| 5 | IO18 | U2.30 (SCK_V/IO18) |
| 6 | IO19 | U2.31 (MISO_V/IO19) |
| 7 | IO23 | U2.37 (MOSI_V/IO23) |
| 8 | RXI | U2.34 (RXD), U3.2 (TXO) |
| 2 | SCL | J6.4, R9.1, U2.36 (IO22) |
| 1 | SDA | J6.3, R6.1, U2.33 (IO21) |
| 9 | TXO | U2.35 (TXD), U3.3 (RXI) |

## J3 · Radio antenna feed

ANT reaches the RFM95W module. JP1 links the separate U.FL jack.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ANT | JP1.2, U4.ANT |

## J4 · SPI access

Access the synchronous serial bus · Exposes 3.3V, GND, IO25, IO27, MISO, MOSI, RESET and more · connects to U2 ESP-WROOM-32NARROW / U4 RFM95W

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | 3.3V | C3.1, C4.1, C5.1, C6.1, C7.1, D1.A, J6.2, R1.2, R4.2, R5.2, R6.2, R9.2 and 5 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, D2.C, J1.GND, J2.1 (GND), J2.2 (GND), J5.10 and 15 more in the pin evidence |
| 5 | IO25 | U2.10 (IO25) |
| 4 | IO27 | U2.12 (IO27) |
| 2 | MISO | U2.14 (MISO_H/IO12), U4.MISO |
| 1 | MOSI | U2.16 (MOSI_H/IO13), U4.MOSI |
| 6 | RESET | C2.1, Q1.3 (C), R1.1, S1.3 (2), S1.4 (2), U2.3 (EN) |
| 3 | SCK | U2.13 (SCK_H/IO14), U4.SCK |

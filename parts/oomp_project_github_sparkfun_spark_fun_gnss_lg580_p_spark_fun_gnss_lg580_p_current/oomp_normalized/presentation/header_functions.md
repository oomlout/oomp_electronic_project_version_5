# SparkFun Quadband GNSS RTK with Heading Breakout - LG580P (Qwiic) · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J9 · I2C and power

3.3V to U2. GND to U1. SCL to U3. SDA to U3.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, C5.1, C8.1, C13.1, D5.2 (A), D11.1 (K1), J4.2 (Pin_2), J6.7 (Pin_7), J7.2 (Pin_2), JP1.2 (B), JP2.2 (B), JP4.1 (A) and 6 more in the pin evidence |
| 1 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C7.2, C8.2, C9.2, C10.1, C11.2, C12.2 and 36 more in the pin evidence |
| 4 | SCL | J4.4 (Pin_4), J7.4 (Pin_4), U3.21 (SCL) |
| 3 | SDA | J4.3 (Pin_3), J7.3 (Pin_3), U3.22 (SDA) |

## J10 · Timing and control

3V3_EN to U2. EVENT to U3. PPS to U3. RTK_STAT to U3. ~{RESET} to U3. ~{SDRY} to U3.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3V3_EN | R9.1, U2.3 (EN) |
| 6 | EVENT | U3.32 (EVENT) |
| 3 | PPS | JP3.2 (B), U3.30 (PPS) |
| 2 | RTK_STAT | JP5.2 (B), U3.16 (RTK_STAT) |
| 4 | ~{RESET} | U3.33 (~{RESET}) |
| 1 | ~{SDRY} | U3.10 (~{SDRY}) |

## J2 · Receiver UART

RXD2 and TXD2 also reach J6. Check JP1 before using the supply contact.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C7.2, C8.2, C9.2, C10.1, C11.2, C12.2 and 36 more in the pin evidence |
| 4 | Net-(J2-Pin_4) | JP1.1 (A) |
| 3 | RXD2 | J6.5 (Pin_5), U3.19 (RXD2) |
| 2 | TXD2 | J6.6 (Pin_6), U3.20 (TXD2) |
| 1 | unconnected-(J2-Pin_1-Pad1) | — |
| 5 | unconnected-(J2-Pin_5-Pad5) | — |

## J6 · Serial and SPI

RXD2 and TXD2 share J2. Separate PICO, POCI, SCK and CS connect to U3.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | 3.3V | C2.1, C5.1, C8.1, C13.1, D5.2 (A), D11.1 (K1), J4.2 (Pin_2), J7.2 (Pin_2), J9.2 (Pin_2), JP1.2 (B), JP2.2 (B), JP4.1 (A) and 6 more in the pin evidence |
| 8 | 5V | C1.1, C7.1, F1.1, JP4.3 (C), R9.2, U1.5 (VCC), U2.1 (VIN), U4.7 (VDD5), U4.8 (VBUS) |
| 9 | GND | BT1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C7.2, C8.2, C9.2, C10.1, C11.2, C12.2 and 36 more in the pin evidence |
| 3 | PICO | U3.7 (MOSI) |
| 2 | POCI | U3.9 (MISO) |
| 5 | RXD2 | J2.3 (Pin_3), U3.19 (RXD2) |
| 1 | SCK | U3.8 (CLK) |
| 6 | TXD2 | J2.2 (Pin_2), U3.20 (TXD2) |
| 4 | ~{CS} | U3.6 (~{CS}) |

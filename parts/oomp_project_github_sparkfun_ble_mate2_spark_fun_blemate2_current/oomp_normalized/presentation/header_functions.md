# Spark Fun BLEMate2 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · FTDI radio serial

RXI and TXO accompany CTS, DTR, VIN and ground.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/contact`

| Contact | Net | Other contacts on the net |
|---|---|---|
| CTS | CTS | JP4.CTS (5) |
| DTR | DTR | JP4.DTR (1) |
| GND | GND | C1.2, C2.2, C3.2, JP2.9, JP3.9, JP4.GND (6), LEDS0.2, R2.1, R7.2, U1.1 (GND), U1.12 (GND), U1.13 (GND) and 12 more in the pin evidence |
| RXI | RXI | JP4.RXI (2), R1.2 |
| TXO | TXO | JP4.TXO (3), Q1.3 (D), R3.1 |
| VCC | VIN | INP0.2, JP2.8, JP4.VCC (4), R3.2 |

## JP4 · Serial access

RXI and TXO reach the module through R1 and Q1. Check CTS and DTR.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| CTS | CTS | JP1.CTS (5) |
| DTR | DTR | JP1.DTR (1) |
| GND | GND | C1.2, C2.2, C3.2, JP1.GND (6), JP2.9, JP3.9, LEDS0.2, R2.1, R7.2, U1.1 (GND), U1.12 (GND), U1.13 (GND) and 12 more in the pin evidence |
| RXI | RXI | JP1.RXI (2), R1.2 |
| TXO | TXO | JP1.TXO (3), Q1.3 (D), R3.1 |
| VCC | VIN | INP0.2, JP1.VCC (4), JP2.8, R3.2 |

## JP2 · Module I/O

AIO0–2, PIO3/4/8 and WAKE reach U1.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | AIO_0 | U1.5 (AIO_0) |
| 2 | AIO_1 | U1.4 (AIO_1) |
| 1 | AIO_2 | U1.3 (AIO_2) |
| 9 | GND | C1.2, C2.2, C3.2, JP1.GND (6), JP3.9, JP4.GND (6), LEDS0.2, R2.1, R7.2, U1.1 (GND), U1.12 (GND), U1.13 (GND) and 12 more in the pin evidence |
| 4 | PIO_3 | U1.8 (PIO_3) |
| 5 | PIO_4 | LED0.A, U1.9 (PIO_4) |
| 6 | PIO_8 | U1.19 (PIO_8/SPI_MISO) |
| 8 | VIN | INP0.2, JP1.VCC (4), JP4.VCC (4), R3.2 |
| 7 | WAKE | R2.2, U1.30 (WAKE) |

## JP3 · Digital I/O

PIO2, PIO5–7 and PIO9–11 reach U1.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | GND | C1.2, C2.2, C3.2, JP1.GND (6), JP2.9, JP4.GND (6), LEDS0.2, R2.1, R7.2, U1.1 (GND), U1.12 (GND), U1.13 (GND) and 12 more in the pin evidence |
| 7 | PIO_2 | U1.21 (PIO_2) |
| 1 | PIO_5 | U1.10 (PIO_5/SPI_CLK) |
| 2 | PIO_6 | U1.11 (PIO_6/SPI_CSB) |
| 3 | PIO_7 | U1.14 (PIO_7/SPI_MOSI) |
| 5 | PIO_9 | LED1.A, U1.26 (PIO_9) |
| 6 | PIO_10 | U1.28 (PIO_10) |
| 4 | PIO_11 | U1.29 (PIO_11) |
| 8 | VDD | C1.1, INP0.1, Q1.1 (G), R4.2, REG0.2, U1.17 (VDD), U1.27 (VBAT) |

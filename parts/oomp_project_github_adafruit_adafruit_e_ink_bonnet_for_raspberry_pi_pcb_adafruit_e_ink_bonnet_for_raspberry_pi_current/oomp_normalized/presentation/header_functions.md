# Adafruit E Ink Bonnet for Raspberry Pi · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## CONN1 · Pi expansion

EPD controls and SPI share this row with BCLK/LRCLK/DIN, SCL/SDA, RXD/TXD and GPIO.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | BCLK | RPI1.12 (GPIO18), RPI1.S12 (GPIO18), U1.16 (BCLK) |
| 25 | DIN | RPI1.40 (GPIO21), RPI1.S40 (GPIO21), U1.1 (DIN) |
| 6 | EPD_BUSY | EINK1.9 (BUSY), RPI1.11 (GPIO17), RPI1.S11 (GPIO17) |
| 16 | EPD_CS | EINK1.12 (CS#), R2.1, RPI1.24 (#SPI_CE0), RPI1.S24 (#SPI_CE0) |
| 9 | EPD_DC | EINK1.11 (D/C#), RPI1.15 (GPIO22), RPI1.S15 (GPIO22) |
| 8 | EPD_RST | EINK1.10 (RES#), R3.1, RPI1.13 (GPIO27), RPI1.S13 (GPIO27) |
| 5 | GPIO4 | RPI1.7 (GPIO4), RPI1.S7 (GPIO4) |
| 18 | GPIO5 | RPI1.29 (GPIO5), RPI1.S29 (GPIO5), SW2.A (P), SW2.A' (P1) |
| 19 | GPIO6 | RPI1.31 (GPIO6), RPI1.S31 (GPIO6), SW1.A (P), SW1.A' (P1) |
| 20 | GPIO12 | RPI1.32 (GPIO12), RPI1.S32 (GPIO12), X1.3 |
| 21 | GPIO13 | RPI1.33 (GPIO13), RPI1.S33 (GPIO13) |
| 22 | GPIO16 | RPI1.36 (GPIO16), RPI1.S36 (GPIO16) |
| 24 | GPIO20 | RPI1.38 (GPIO20), RPI1.S38 (GPIO20) |
| 10 | GPIO23 | RPI1.16 (GPIO23), RPI1.S16 (GPIO23) |
| 11 | GPIO24 | RPI1.18 (GPIO24), RPI1.S18 (GPIO24) |
| 12 | GPIO25 | RPI1.22 (GPIO25), RPI1.S22 (GPIO25) |
| 23 | LRCLK | RPI1.35 (GPIO19), RPI1.S35 (GPIO19), U1.14 (LRCLK) |
| 14 | MISO | EINK1.14 (SDIO), R5.1, RPI1.21 (SPI_MISO), RPI1.S21 (SPI_MISO) |
| 13 | MOSI | R5.2, RPI1.19 (SPI_MOSI), RPI1.S19 (SPI_MOSI) |
| 4 | RXD | RPI1.10 (RXD), RPI1.S10 (RXD) |
| 2 | SCL | CONN2.4 (SCL), R8.2, RPI1.5 (SCL), RPI1.S5 (SCL) |
| 15 | SCLK | EINK1.13 (SCK), RPI1.23 (SPI_SCLK), RPI1.S23 (SPI_SCLK) |
| 1 | SDA | CONN2.3 (SDA), R7.2, RPI1.3 (SDA), RPI1.S3 (SDA) |
| 17 | SPI_CE1 | RPI1.26 (#SPI_CE1), RPI1.S26 (#SPI_CE1) |
| 3 | TXD | RPI1.8 (TXD), RPI1.S8 (TXD) |

## JP1 · Power rails

Shared contacts on +5V.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +5V | C1.1, C2.1, GAIN0.1, R4.2, RPI1.2 (5.0V), RPI1.4 (5.0V), RPI1.S2 (5.0V), RPI1.S4 (5.0V), U1.7 (VDD), U1.8 (VDD), X1.2 |
| 2 | +5V | C1.1, C2.1, GAIN0.1, R4.2, RPI1.2 (5.0V), RPI1.4 (5.0V), RPI1.S2 (5.0V), RPI1.S4 (5.0V), U1.7 (VDD), U1.8 (VDD), X1.2 |
| 3 | +5V | C1.1, C2.1, GAIN0.1, R4.2, RPI1.2 (5.0V), RPI1.4 (5.0V), RPI1.S2 (5.0V), RPI1.S4 (5.0V), U1.7 (VDD), U1.8 (VDD), X1.2 |
| 4 | +5V | C1.1, C2.1, GAIN0.1, R4.2, RPI1.2 (5.0V), RPI1.4 (5.0V), RPI1.S2 (5.0V), RPI1.S4 (5.0V), U1.7 (VDD), U1.8 (VDD), X1.2 |
| 5 | +5V | C1.1, C2.1, GAIN0.1, R4.2, RPI1.2 (5.0V), RPI1.4 (5.0V), RPI1.S2 (5.0V), RPI1.S4 (5.0V), U1.7 (VDD), U1.8 (VDD), X1.2 |

## JP2 · Power rails

Shared contacts on 3.3V.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3.1, C15.2, CONN2.2 (V+), EINK1.15 (VDDIO), EINK1.16 (VCI), L1.P$2 (2), R2.2, R3.2, R7.1, R8.1, RPI1.1 (3.3V), RPI1.17 (3.3V) and 2 more in the pin evidence |
| 2 | 3.3V | C3.1, C15.2, CONN2.2 (V+), EINK1.15 (VDDIO), EINK1.16 (VCI), L1.P$2 (2), R2.2, R3.2, R7.1, R8.1, RPI1.1 (3.3V), RPI1.17 (3.3V) and 2 more in the pin evidence |
| 3 | 3.3V | C3.1, C15.2, CONN2.2 (V+), EINK1.15 (VDDIO), EINK1.16 (VCI), L1.P$2 (2), R2.2, R3.2, R7.1, R8.1, RPI1.1 (3.3V), RPI1.17 (3.3V) and 2 more in the pin evidence |
| 4 | 3.3V | C3.1, C15.2, CONN2.2 (V+), EINK1.15 (VDDIO), EINK1.16 (VCI), L1.P$2 (2), R2.2, R3.2, R7.1, R8.1, RPI1.1 (3.3V), RPI1.17 (3.3V) and 2 more in the pin evidence |
| 5 | 3.3V | C3.1, C15.2, CONN2.2 (V+), EINK1.15 (VDDIO), EINK1.16 (VCI), L1.P$2 (2), R2.2, R3.2, R7.1, R8.1, RPI1.1 (3.3V), RPI1.17 (3.3V) and 2 more in the pin evidence |

## JP3 · Ground access

Shared contacts on GND.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C8.1, C15.1, C16.1, C22.1, C23.1, C24.1 and 38 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C8.1, C15.1, C16.1, C22.1, C23.1, C24.1 and 38 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C8.1, C15.1, C16.1, C22.1, C23.1, C24.1 and 38 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C8.1, C15.1, C16.1, C22.1, C23.1, C24.1 and 38 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C8.1, C15.1, C16.1, C22.1, C23.1, C24.1 and 38 more in the pin evidence |

## RPI1 · Pi e-paper and audio I/O

EPD_CS, EPD_DC, EPD_RST and EPD_BUSY accompany SPI and the BCLK, LRCLK and DIN audio path.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/host/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C1.1, C2.1, GAIN0.1, JP1.1, JP1.2, JP1.3, JP1.4, JP1.5, R4.2, U1.7 (VDD), U1.8 (VDD), X1.2 |
| 4 | +5V | C1.1, C2.1, GAIN0.1, JP1.1, JP1.2, JP1.3, JP1.4, JP1.5, R4.2, U1.7 (VDD), U1.8 (VDD), X1.2 |
| S2 | +5V | C1.1, C2.1, GAIN0.1, JP1.1, JP1.2, JP1.3, JP1.4, JP1.5, R4.2, U1.7 (VDD), U1.8 (VDD), X1.2 |
| S4 | +5V | C1.1, C2.1, GAIN0.1, JP1.1, JP1.2, JP1.3, JP1.4, JP1.5, R4.2, U1.7 (VDD), U1.8 (VDD), X1.2 |
| 1 | 3.3V | C3.1, C15.2, CONN2.2 (V+), EINK1.15 (VDDIO), EINK1.16 (VCI), JP2.1, JP2.2, JP2.3, JP2.4, JP2.5, L1.P$2 (2), R2.2 and 3 more in the pin evidence |
| 17 | 3.3V | C3.1, C15.2, CONN2.2 (V+), EINK1.15 (VDDIO), EINK1.16 (VCI), JP2.1, JP2.2, JP2.3, JP2.4, JP2.5, L1.P$2 (2), R2.2 and 3 more in the pin evidence |
| S1 | 3.3V | C3.1, C15.2, CONN2.2 (V+), EINK1.15 (VDDIO), EINK1.16 (VCI), JP2.1, JP2.2, JP2.3, JP2.4, JP2.5, L1.P$2 (2), R2.2 and 3 more in the pin evidence |
| S17 | 3.3V | C3.1, C15.2, CONN2.2 (V+), EINK1.15 (VDDIO), EINK1.16 (VCI), JP2.1, JP2.2, JP2.3, JP2.4, JP2.5, L1.P$2 (2), R2.2 and 3 more in the pin evidence |
| 12 | BCLK | CONN1.7, U1.16 (BCLK) |
| S12 | BCLK | CONN1.7, U1.16 (BCLK) |
| 40 | DIN | CONN1.25, U1.1 (DIN) |
| S40 | DIN | CONN1.25, U1.1 (DIN) |
| 28 | EECLK | — |
| S28 | EECLK | — |
| 27 | EEDATA | — |
| S27 | EEDATA | — |
| 11 | EPD_BUSY | CONN1.6, EINK1.9 (BUSY) |
| S11 | EPD_BUSY | CONN1.6, EINK1.9 (BUSY) |
| 24 | EPD_CS | CONN1.16, EINK1.12 (CS#), R2.1 |
| S24 | EPD_CS | CONN1.16, EINK1.12 (CS#), R2.1 |
| 15 | EPD_DC | CONN1.9, EINK1.11 (D/C#) |
| S15 | EPD_DC | CONN1.9, EINK1.11 (D/C#) |
| 13 | EPD_RST | CONN1.8, EINK1.10 (RES#), R3.1 |
| S13 | EPD_RST | CONN1.8, EINK1.10 (RES#), R3.1 |
| 14 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C8.1, C15.1, C16.1, C22.1, C23.1, C24.1 and 27 more in the pin evidence |
| 20 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C8.1, C15.1, C16.1, C22.1, C23.1, C24.1 and 27 more in the pin evidence |
| 25 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C8.1, C15.1, C16.1, C22.1, C23.1, C24.1 and 27 more in the pin evidence |
| 30 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C8.1, C15.1, C16.1, C22.1, C23.1, C24.1 and 27 more in the pin evidence |
| 34 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C8.1, C15.1, C16.1, C22.1, C23.1, C24.1 and 27 more in the pin evidence |
| 39 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C8.1, C15.1, C16.1, C22.1, C23.1, C24.1 and 27 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C8.1, C15.1, C16.1, C22.1, C23.1, C24.1 and 27 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C8.1, C15.1, C16.1, C22.1, C23.1, C24.1 and 27 more in the pin evidence |
| S14 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C8.1, C15.1, C16.1, C22.1, C23.1, C24.1 and 27 more in the pin evidence |
| S20 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C8.1, C15.1, C16.1, C22.1, C23.1, C24.1 and 27 more in the pin evidence |
| S25 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C8.1, C15.1, C16.1, C22.1, C23.1, C24.1 and 27 more in the pin evidence |
| S30 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C8.1, C15.1, C16.1, C22.1, C23.1, C24.1 and 27 more in the pin evidence |
| S34 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C8.1, C15.1, C16.1, C22.1, C23.1, C24.1 and 27 more in the pin evidence |
| S39 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C8.1, C15.1, C16.1, C22.1, C23.1, C24.1 and 27 more in the pin evidence |
| S6 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C8.1, C15.1, C16.1, C22.1, C23.1, C24.1 and 27 more in the pin evidence |
| S9 | GND | C1.2, C2.2, C3.2, C4.1, C5.2, C6.2, C8.1, C15.1, C16.1, C22.1, C23.1, C24.1 and 27 more in the pin evidence |
| 7 | GPIO4 | CONN1.5 |
| S7 | GPIO4 | CONN1.5 |
| 29 | GPIO5 | CONN1.18, SW2.A (P), SW2.A' (P1) |
| S29 | GPIO5 | CONN1.18, SW2.A (P), SW2.A' (P1) |
| 31 | GPIO6 | CONN1.19, SW1.A (P), SW1.A' (P1) |
| S31 | GPIO6 | CONN1.19, SW1.A (P), SW1.A' (P1) |
| 32 | GPIO12 | CONN1.20, X1.3 |
| S32 | GPIO12 | CONN1.20, X1.3 |
| 33 | GPIO13 | CONN1.21 |
| S33 | GPIO13 | CONN1.21 |
| 36 | GPIO16 | CONN1.22 |
| S36 | GPIO16 | CONN1.22 |
| 38 | GPIO20 | CONN1.24 |
| S38 | GPIO20 | CONN1.24 |
| 16 | GPIO23 | CONN1.10 |
| S16 | GPIO23 | CONN1.10 |
| 18 | GPIO24 | CONN1.11 |
| S18 | GPIO24 | CONN1.11 |
| 22 | GPIO25 | CONN1.12 |
| S22 | GPIO25 | CONN1.12 |
| 37 | GPIO26 | — |
| S37 | GPIO26 | — |
| 35 | LRCLK | CONN1.23, U1.14 (LRCLK) |
| S35 | LRCLK | CONN1.23, U1.14 (LRCLK) |
| 21 | MISO | CONN1.14, EINK1.14 (SDIO), R5.1 |
| S21 | MISO | CONN1.14, EINK1.14 (SDIO), R5.1 |
| 19 | MOSI | CONN1.13, R5.2 |
| S19 | MOSI | CONN1.13, R5.2 |
| 10 | RXD | CONN1.4 |
| S10 | RXD | CONN1.4 |
| 5 | SCL | CONN1.2, CONN2.4 (SCL), R8.2 |
| S5 | SCL | CONN1.2, CONN2.4 (SCL), R8.2 |
| 23 | SCLK | CONN1.15, EINK1.13 (SCK) |
| S23 | SCLK | CONN1.15, EINK1.13 (SCK) |
| 3 | SDA | CONN1.1, CONN2.3 (SDA), R7.2 |
| S3 | SDA | CONN1.1, CONN2.3 (SDA), R7.2 |
| 26 | SPI_CE1 | CONN1.17 |
| S26 | SPI_CE1 | CONN1.17 |
| 8 | TXD | CONN1.3 |
| S8 | TXD | CONN1.3 |

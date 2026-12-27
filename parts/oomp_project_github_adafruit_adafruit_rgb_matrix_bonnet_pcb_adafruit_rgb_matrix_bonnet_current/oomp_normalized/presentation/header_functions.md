# Adafruit RGB Matrix Bonnet · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## CONN1 · Pi buses and GPIO

SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GPIO4 | RPI1.7 (GPIO4), RPI1.S7 (GPIO4), U3.9 (A8) |
| 18 | GPIO5 | RPI1.29 (GPIO5), RPI1.S29 (GPIO5), U5.9 (A8) |
| 19 | GPIO6 | RPI1.31 (GPIO6), RPI1.S31 (GPIO6), U5.8 (A7) |
| 20 | GPIO12 | RPI1.32 (GPIO12), RPI1.S32 (GPIO12), U5.7 (A6) |
| 21 | GPIO13 | RPI1.33 (GPIO13), RPI1.S33 (GPIO13), U5.6 (A5) |
| 22 | GPIO16 | RPI1.36 (GPIO16), RPI1.S36 (GPIO16), U5.5 (A4) |
| 6 | GPIO17 | RPI1.11 (GPIO17), RPI1.S11 (GPIO17), U3.8 (A7) |
| 7 | GPIO18 | RPI1.12 (GPIO18), RPI1.S12 (GPIO18) |
| 23 | GPIO19 | RPI1.35 (GPIO19), RPI1.S35 (GPIO19) |
| 24 | GPIO20 | RPI1.38 (GPIO20), RPI1.S38 (GPIO20), U5.3 (A2) |
| 25 | GPIO21 | RPI1.40 (GPIO21), RPI1.S40 (GPIO21), U5.2 (A1) |
| 9 | GPIO22 | RPI1.15 (GPIO22), RPI1.S15 (GPIO22), U3.6 (A5) |
| 10 | GPIO23 | RPI1.16 (GPIO23), RPI1.S16 (GPIO23), U3.5 (A4) |
| 11 | GPIO24 | RPI1.18 (GPIO24), RPI1.S18 (GPIO24), U3.4 (A3) |
| 12 | GPIO25 | RPI1.22 (GPIO25), RPI1.S22 (GPIO25) |
| 8 | GPIO27 | RPI1.13 (GPIO27), RPI1.S13 (GPIO27), U3.7 (A6) |
| 4 | RXD | RPI1.10 (RXD), RPI1.S10 (RXD) |
| 2 | SCL | RPI1.5 (SCL), RPI1.S5 (SCL) |
| 1 | SDA | RPI1.3 (SDA), RPI1.S3 (SDA) |
| 16 | SPI_CE0 | RPI1.24 (#SPI_CE0), RPI1.S24 (#SPI_CE0) |
| 17 | SPI_CE1 | RPI1.26 (#SPI_CE1), RPI1.S26 (#SPI_CE1) |
| 14 | SPI_MISO | RPI1.21 (SPI_MISO), RPI1.S21 (SPI_MISO) |
| 13 | SPI_MOSI | RPI1.19 (SPI_MOSI), RPI1.S19 (SPI_MOSI) |
| 15 | SPI_SCLK | RPI1.23 (SPI_SCLK), RPI1.S23 (SPI_SCLK) |
| 3 | TXD | RPI1.8 (TXD), RPI1.S8 (TXD) |

## JP1 · Power rails

Shared contacts on +5V, 3.3V, GND.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +5V | D1.C, RPI1.2 (5.0V), RPI1.4 (5.0V), RPI1.S2 (5.0V), RPI1.S4 (5.0V), U3.1 (T/R), U3.20 (VCC), U5.1 (T/R), U5.20 (VCC) |
| 2 | 3.3V | RPI1.1 (3.3V), RPI1.17 (3.3V), RPI1.S1 (3.3V), RPI1.S17 (3.3V) |
| 3 | GND | IC3.2 (GND), JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND) and 17 more in the pin evidence |

## JP15 · RGB matrix

Data and address lines share CLK and LAT. Check the E selection link.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | CLK | U3.12 (B7) |
| 4 | GND | IC3.2 (GND), JP1.3, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND) and 17 more in the pin evidence |
| 14 | LAT | U5.18 (B1) |
| 9 | M1_A | U3.14 (B5) |
| 10 | M1_B | U5.16 (B3) |
| 3 | M1_B1 | U5.12 (B7) |
| 7 | M1_B2 | U3.15 (B4) |
| 11 | M1_C | U3.13 (B6) |
| 12 | M1_D | U5.17 (B2) |
| 8 | M1_E' | SJ1.1 |
| 16 | M1_E'' | SJ1.3 |
| 2 | M1_G1 | U5.14 (B5) |
| 6 | M1_G2 | U5.15 (B4) |
| 1 | M1_R1 | U5.11 (B8) |
| 5 | M1_R2 | U5.13 (B6) |
| 15 | OE | U3.11 (B8) |

## RPI1 · Pi matrix display I/O

Pi GPIO positions feed the matrix control and parallel data paths alongside power and ground.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/host/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | D1.C, JP1.1, U3.1 (T/R), U3.20 (VCC), U5.1 (T/R), U5.20 (VCC) |
| 4 | +5V | D1.C, JP1.1, U3.1 (T/R), U3.20 (VCC), U5.1 (T/R), U5.20 (VCC) |
| S2 | +5V | D1.C, JP1.1, U3.1 (T/R), U3.20 (VCC), U5.1 (T/R), U5.20 (VCC) |
| S4 | +5V | D1.C, JP1.1, U3.1 (T/R), U3.20 (VCC), U5.1 (T/R), U5.20 (VCC) |
| 1 | 3.3V | JP1.2 |
| 17 | 3.3V | JP1.2 |
| S1 | 3.3V | JP1.2 |
| S17 | 3.3V | JP1.2 |
| 28 | EECLK | — |
| S28 | EECLK | — |
| 27 | EEDATA | — |
| S27 | EEDATA | — |
| 14 | GND | IC3.2 (GND), JP1.3, JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, U3.10 (GND), U3.19 (/OE), U3.2 (A1), U3.3 (A2), U5.10 (GND), U5.19 (/OE) and 2 more in the pin evidence |
| 20 | GND | IC3.2 (GND), JP1.3, JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, U3.10 (GND), U3.19 (/OE), U3.2 (A1), U3.3 (A2), U5.10 (GND), U5.19 (/OE) and 2 more in the pin evidence |
| 25 | GND | IC3.2 (GND), JP1.3, JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, U3.10 (GND), U3.19 (/OE), U3.2 (A1), U3.3 (A2), U5.10 (GND), U5.19 (/OE) and 2 more in the pin evidence |
| 30 | GND | IC3.2 (GND), JP1.3, JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, U3.10 (GND), U3.19 (/OE), U3.2 (A1), U3.3 (A2), U5.10 (GND), U5.19 (/OE) and 2 more in the pin evidence |
| 34 | GND | IC3.2 (GND), JP1.3, JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, U3.10 (GND), U3.19 (/OE), U3.2 (A1), U3.3 (A2), U5.10 (GND), U5.19 (/OE) and 2 more in the pin evidence |
| 39 | GND | IC3.2 (GND), JP1.3, JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, U3.10 (GND), U3.19 (/OE), U3.2 (A1), U3.3 (A2), U5.10 (GND), U5.19 (/OE) and 2 more in the pin evidence |
| 6 | GND | IC3.2 (GND), JP1.3, JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, U3.10 (GND), U3.19 (/OE), U3.2 (A1), U3.3 (A2), U5.10 (GND), U5.19 (/OE) and 2 more in the pin evidence |
| 9 | GND | IC3.2 (GND), JP1.3, JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, U3.10 (GND), U3.19 (/OE), U3.2 (A1), U3.3 (A2), U5.10 (GND), U5.19 (/OE) and 2 more in the pin evidence |
| S14 | GND | IC3.2 (GND), JP1.3, JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, U3.10 (GND), U3.19 (/OE), U3.2 (A1), U3.3 (A2), U5.10 (GND), U5.19 (/OE) and 2 more in the pin evidence |
| S20 | GND | IC3.2 (GND), JP1.3, JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, U3.10 (GND), U3.19 (/OE), U3.2 (A1), U3.3 (A2), U5.10 (GND), U5.19 (/OE) and 2 more in the pin evidence |
| S25 | GND | IC3.2 (GND), JP1.3, JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, U3.10 (GND), U3.19 (/OE), U3.2 (A1), U3.3 (A2), U5.10 (GND), U5.19 (/OE) and 2 more in the pin evidence |
| S30 | GND | IC3.2 (GND), JP1.3, JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, U3.10 (GND), U3.19 (/OE), U3.2 (A1), U3.3 (A2), U5.10 (GND), U5.19 (/OE) and 2 more in the pin evidence |
| S34 | GND | IC3.2 (GND), JP1.3, JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, U3.10 (GND), U3.19 (/OE), U3.2 (A1), U3.3 (A2), U5.10 (GND), U5.19 (/OE) and 2 more in the pin evidence |
| S39 | GND | IC3.2 (GND), JP1.3, JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, U3.10 (GND), U3.19 (/OE), U3.2 (A1), U3.3 (A2), U5.10 (GND), U5.19 (/OE) and 2 more in the pin evidence |
| S6 | GND | IC3.2 (GND), JP1.3, JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, U3.10 (GND), U3.19 (/OE), U3.2 (A1), U3.3 (A2), U5.10 (GND), U5.19 (/OE) and 2 more in the pin evidence |
| S9 | GND | IC3.2 (GND), JP1.3, JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, U3.10 (GND), U3.19 (/OE), U3.2 (A1), U3.3 (A2), U5.10 (GND), U5.19 (/OE) and 2 more in the pin evidence |
| 7 | GPIO4 | CONN1.5, U3.9 (A8) |
| S7 | GPIO4 | CONN1.5, U3.9 (A8) |
| 29 | GPIO5 | CONN1.18, U5.9 (A8) |
| S29 | GPIO5 | CONN1.18, U5.9 (A8) |
| 31 | GPIO6 | CONN1.19, U5.8 (A7) |
| S31 | GPIO6 | CONN1.19, U5.8 (A7) |
| 32 | GPIO12 | CONN1.20, U5.7 (A6) |
| S32 | GPIO12 | CONN1.20, U5.7 (A6) |
| 33 | GPIO13 | CONN1.21, U5.6 (A5) |
| S33 | GPIO13 | CONN1.21, U5.6 (A5) |
| 36 | GPIO16 | CONN1.22, U5.5 (A4) |
| S36 | GPIO16 | CONN1.22, U5.5 (A4) |
| 11 | GPIO17 | CONN1.6, U3.8 (A7) |
| S11 | GPIO17 | CONN1.6, U3.8 (A7) |
| 12 | GPIO18 | CONN1.7 |
| S12 | GPIO18 | CONN1.7 |
| 35 | GPIO19 | CONN1.23 |
| S35 | GPIO19 | CONN1.23 |
| 38 | GPIO20 | CONN1.24, U5.3 (A2) |
| S38 | GPIO20 | CONN1.24, U5.3 (A2) |
| 40 | GPIO21 | CONN1.25, U5.2 (A1) |
| S40 | GPIO21 | CONN1.25, U5.2 (A1) |
| 15 | GPIO22 | CONN1.9, U3.6 (A5) |
| S15 | GPIO22 | CONN1.9, U3.6 (A5) |
| 16 | GPIO23 | CONN1.10, U3.5 (A4) |
| S16 | GPIO23 | CONN1.10, U3.5 (A4) |
| 18 | GPIO24 | CONN1.11, U3.4 (A3) |
| S18 | GPIO24 | CONN1.11, U3.4 (A3) |
| 22 | GPIO25 | CONN1.12 |
| S22 | GPIO25 | CONN1.12 |
| 37 | GPIO26 | U5.4 (A3) |
| S37 | GPIO26 | U5.4 (A3) |
| 13 | GPIO27 | CONN1.8, U3.7 (A6) |
| S13 | GPIO27 | CONN1.8, U3.7 (A6) |
| 10 | RXD | CONN1.4 |
| S10 | RXD | CONN1.4 |
| 5 | SCL | CONN1.2 |
| S5 | SCL | CONN1.2 |
| 3 | SDA | CONN1.1 |
| S3 | SDA | CONN1.1 |
| 24 | SPI_CE0 | CONN1.16 |
| S24 | SPI_CE0 | CONN1.16 |
| 26 | SPI_CE1 | CONN1.17 |
| S26 | SPI_CE1 | CONN1.17 |
| 21 | SPI_MISO | CONN1.14 |
| S21 | SPI_MISO | CONN1.14 |
| 19 | SPI_MOSI | CONN1.13 |
| S19 | SPI_MOSI | CONN1.13 |
| 23 | SPI_SCLK | CONN1.15 |
| S23 | SPI_SCLK | CONN1.15 |
| 8 | TXD | CONN1.3 |
| S8 | TXD | CONN1.3 |

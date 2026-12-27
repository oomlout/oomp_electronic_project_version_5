# Adafruit RGB Matrix HAT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## CONN1 · Pi buses and GPIO

SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GPIO4 | JP2.1, RPI1.7 (GPIO4), U3.9 (A8) |
| 18 | GPIO5 | JP7.1, RPI1.29 (GPIO5), U5.9 (A8) |
| 19 | GPIO6 | JP8.1, RPI1.31 (GPIO6), U5.8 (A7) |
| 20 | GPIO12 | JP9.1, RPI1.32 (GPIO12), U5.7 (A6) |
| 21 | GPIO13 | JP10.1, RPI1.33 (GPIO13), U5.6 (A5) |
| 22 | GPIO16 | JP11.1, RPI1.36 (GPIO16), U5.5 (A4) |
| 6 | GPIO17 | JP3.1, RPI1.11 (GPIO17), U3.8 (A7) |
| 7 | GPIO18 | RPI1.12 (GPIO18) |
| 23 | GPIO19 | RPI1.35 (GPIO19) |
| 24 | GPIO20 | JP13.1, RPI1.38 (GPIO20), U5.3 (A2) |
| 25 | GPIO21 | JP14.1, RPI1.40 (GPIO21), U5.2 (A1) |
| 9 | GPIO22 | JP5.1, RPI1.15 (GPIO22), U3.6 (A5) |
| 10 | GPIO23 | JP6.1, RPI1.16 (GPIO23), U3.5 (A4) |
| 11 | GPIO24 | JP1.1, RPI1.18 (GPIO24), U3.4 (A3) |
| 12 | GPIO25 | RPI1.22 (GPIO25) |
| 8 | GPIO27 | JP4.1, RPI1.13 (GPIO27), U3.7 (A6) |
| 4 | RXD | RPI1.10 (RXD) |
| 2 | SCL | RPI1.5 (SCL), U4.6 (SCL) |
| 1 | SDA | RPI1.3 (SDA), U4.5 (SDA) |
| 16 | SPI_CE0 | RPI1.24 (#SPI_CE0) |
| 17 | SPI_CE1 | RPI1.26 (#SPI_CE1) |
| 14 | SPI_MISO | RPI1.21 (SPI_MISO) |
| 13 | SPI_MOSI | RPI1.19 (SPI_MOSI) |
| 15 | SPI_SCLK | RPI1.23 (SPI_SCLK) |
| 3 | TXD | RPI1.8 (TXD) |

## JP15 · RGB matrix

Data and address lines share CLK and LAT. Check the E selection link.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | CLK | U3.12 (B7) |
| 4 | GND | B1.-, IC3.2 (GND), MATRIX_PWR0.P$3 (P1), R4.2, R13.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND) and 15 more in the pin evidence |
| 14 | LAT | U5.18 (B1) |
| 9 | M1_A | U3.14 (B5) |
| 10 | M1_B | U5.16 (B3) |
| 3 | M1_B1 | U5.12 (B7) |
| 7 | M1_B2 | U3.15 (B4) |
| 11 | M1_C | U3.13 (B6) |
| 12 | M1_D | U5.17 (B2) |
| 8 | M1_E' | SJ2.1 |
| 16 | M1_E'' | SJ2.3 |
| 2 | M1_G1 | U5.14 (B5) |
| 6 | M1_G2 | U5.15 (B4) |
| 1 | M1_R1 | U5.11 (B8) |
| 5 | M1_R2 | U5.13 (B6) |
| 15 | OE | U3.11 (B8) |

## JP1 · Digital I/O

GPIO24 reaches the Pi row.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO24 | CONN1.11, RPI1.18 (GPIO24), U3.4 (A3) |

## JP10 · Digital I/O

GPIO13 reaches the Pi row.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO13 | CONN1.21, RPI1.33 (GPIO13), U5.6 (A5) |

## JP11 · Digital I/O

GPIO16 reaches the Pi row.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO16 | CONN1.22, RPI1.36 (GPIO16), U5.5 (A4) |

## JP12 · Digital I/O

GPIO26 reaches the Pi row.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO26 | RPI1.37 (GPIO26), U5.4 (A3) |

## JP13 · Digital I/O

GPIO20 reaches the Pi row.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO20 | CONN1.24, RPI1.38 (GPIO20), U5.3 (A2) |

## JP14 · Digital I/O

GPIO21 reaches the Pi row.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO21 | CONN1.25, RPI1.40 (GPIO21), U5.2 (A1) |

## JP2 · Digital I/O

GPIO4 reaches the Pi row.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO4 | CONN1.5, RPI1.7 (GPIO4), U3.9 (A8) |

## JP3 · Digital I/O

GPIO17 reaches the Pi row.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO17 | CONN1.6, RPI1.11 (GPIO17), U3.8 (A7) |

## JP4 · Digital I/O

GPIO27 reaches the Pi row.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO27 | CONN1.8, RPI1.13 (GPIO27), U3.7 (A6) |

## JP5 · Digital I/O

GPIO22 reaches the Pi row.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO22 | CONN1.9, RPI1.15 (GPIO22), U3.6 (A5) |

## JP6 · Digital I/O

GPIO23 reaches the Pi row.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO23 | CONN1.10, RPI1.16 (GPIO23), U3.5 (A4) |

## JP7 · Digital I/O

GPIO5 reaches the Pi row.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO5 | CONN1.18, RPI1.29 (GPIO5), U5.9 (A8) |

## JP8 · Digital I/O

GPIO6 reaches the Pi row.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO6 | CONN1.19, RPI1.31 (GPIO6), U5.8 (A7) |

## JP9 · Digital I/O

GPIO12 reaches the Pi row.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO12 | CONN1.20, RPI1.32 (GPIO12), U5.7 (A6) |

## RPI1 · Pi matrix display I/O

Pi GPIO positions feed the matrix control and parallel data paths alongside power and ground.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/host/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | D1.C, U3.1 (T/R), U3.20 (VCC), U4.8 (VCC), U5.1 (T/R), U5.20 (VCC) |
| 4 | +5V | D1.C, U3.1 (T/R), U3.20 (VCC), U4.8 (VCC), U5.1 (T/R), U5.20 (VCC) |
| 1 | 3.3V | R1.2, R2.2, R3.2, U1.8 (VCC) |
| 17 | 3.3V | R1.2, R2.2, R3.2, U1.8 (VCC) |
| 28 | EECLK | R2.1, U1.6 (SCL) |
| 27 | EEDATA | R1.1, U1.5 (SDA) |
| 14 | GND | B1.-, IC3.2 (GND), JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, SJ1.1, U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U3.10 (GND) and 8 more in the pin evidence |
| 20 | GND | B1.-, IC3.2 (GND), JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, SJ1.1, U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U3.10 (GND) and 8 more in the pin evidence |
| 25 | GND | B1.-, IC3.2 (GND), JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, SJ1.1, U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U3.10 (GND) and 8 more in the pin evidence |
| 30 | GND | B1.-, IC3.2 (GND), JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, SJ1.1, U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U3.10 (GND) and 8 more in the pin evidence |
| 34 | GND | B1.-, IC3.2 (GND), JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, SJ1.1, U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U3.10 (GND) and 8 more in the pin evidence |
| 39 | GND | B1.-, IC3.2 (GND), JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, SJ1.1, U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U3.10 (GND) and 8 more in the pin evidence |
| 6 | GND | B1.-, IC3.2 (GND), JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, SJ1.1, U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U3.10 (GND) and 8 more in the pin evidence |
| 9 | GND | B1.-, IC3.2 (GND), JP15.4, MATRIX_PWR0.P$3 (P1), R4.2, R13.1, SJ1.1, U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U3.10 (GND) and 8 more in the pin evidence |
| 7 | GPIO4 | CONN1.5, JP2.1, U3.9 (A8) |
| 29 | GPIO5 | CONN1.18, JP7.1, U5.9 (A8) |
| 31 | GPIO6 | CONN1.19, JP8.1, U5.8 (A7) |
| 32 | GPIO12 | CONN1.20, JP9.1, U5.7 (A6) |
| 33 | GPIO13 | CONN1.21, JP10.1, U5.6 (A5) |
| 36 | GPIO16 | CONN1.22, JP11.1, U5.5 (A4) |
| 11 | GPIO17 | CONN1.6, JP3.1, U3.8 (A7) |
| 12 | GPIO18 | CONN1.7 |
| 35 | GPIO19 | CONN1.23 |
| 38 | GPIO20 | CONN1.24, JP13.1, U5.3 (A2) |
| 40 | GPIO21 | CONN1.25, JP14.1, U5.2 (A1) |
| 15 | GPIO22 | CONN1.9, JP5.1, U3.6 (A5) |
| 16 | GPIO23 | CONN1.10, JP6.1, U3.5 (A4) |
| 18 | GPIO24 | CONN1.11, JP1.1, U3.4 (A3) |
| 22 | GPIO25 | CONN1.12 |
| 37 | GPIO26 | JP12.1, U5.4 (A3) |
| 13 | GPIO27 | CONN1.8, JP4.1, U3.7 (A6) |
| 10 | RXD | CONN1.4 |
| 5 | SCL | CONN1.2, U4.6 (SCL) |
| 3 | SDA | CONN1.1, U4.5 (SDA) |
| 24 | SPI_CE0 | CONN1.16 |
| 26 | SPI_CE1 | CONN1.17 |
| 21 | SPI_MISO | CONN1.14 |
| 19 | SPI_MOSI | CONN1.13 |
| 23 | SPI_SCLK | CONN1.15 |
| 8 | TXD | CONN1.3 |

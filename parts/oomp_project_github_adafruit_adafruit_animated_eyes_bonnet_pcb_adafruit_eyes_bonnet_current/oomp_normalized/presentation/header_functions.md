# Adafruit Eyes Bonnet · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Display 1

SPI0 CE0 selects this panel. DC and RST are common. Check the local 3V contact.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | 3V-1 | — |
| 10 | 5.0V | JP2.10, JP3.11, JP4.11, JP5.1, JP5.2, JP5.3, RPI1.2 (5.0V), RPI1.4 (5.0V) |
| 8 | CD1 | — |
| 3 | DC | CONN1.17, JP2.3, JP3.3, JP4.3, RPI1.29 (GPIO5) |
| 11 | GND | C1.1, JP2.11, JP3.9, JP4.9, JP7.1, JP7.2, JP7.3, JP10.1, JP10.2, JP10.3, JP10.4, RPI1.14 (GND) and 9 more in the pin evidence |
| 4 | RST | CONN1.18, JP2.4, JP3.4, JP4.4, RPI1.31 (GPIO6) |
| 6 | SC1 | — |
| 5 | SPI0_CE0 | CONN1.15, JP3.5, RPI1.24 (#SPI_CE0) |
| 7 | SPI0_MISO | CONN1.13, JP3.7, RPI1.21 (SPI_MISO) |
| 1 | SPI0_MOSI | CONN1.12, JP3.6, RPI1.19 (SPI_MOSI) |
| 2 | SPI0_SCLK | CONN1.14, JP3.8, RPI1.23 (SPI_SCLK) |

## JP2 · Display 2

SPI1 CE2 selects this panel. DC and RST are common. Check the local 3V contact.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | 3V-2 | — |
| 10 | 5.0V | JP1.10, JP3.11, JP4.11, JP5.1, JP5.2, JP5.3, RPI1.2 (5.0V), RPI1.4 (5.0V) |
| 8 | CD2 | — |
| 3 | DC | CONN1.17, JP1.3, JP3.3, JP4.3, RPI1.29 (GPIO5) |
| 11 | GND | C1.1, JP1.11, JP3.9, JP4.9, JP7.1, JP7.2, JP7.3, JP10.1, JP10.2, JP10.3, JP10.4, RPI1.14 (GND) and 9 more in the pin evidence |
| 4 | RST | CONN1.18, JP1.4, JP3.4, JP4.4, RPI1.31 (GPIO6) |
| 6 | SC2 | — |
| 5 | SPI1_CE2 | CONN1.20, JP4.5, RPI1.36 (GPIO16) |
| 7 | SPI1_MISO | CONN1.21, JP4.7, RPI1.35 (GPIO19) |
| 1 | SPI1_MOSI | CONN1.22, JP4.6, RPI1.38 (GPIO20) |
| 2 | SPI1_SCLK | CONN1.23, JP4.8, RPI1.40 (GPIO21) |

## JP3 · Display 3

SPI0 CE0 selects this panel. DC and RST are common. Check the local 3V contact.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | 3V-3 | — |
| 11 | 5.0V | JP1.10, JP2.10, JP4.11, JP5.1, JP5.2, JP5.3, RPI1.2 (5.0V), RPI1.4 (5.0V) |
| 2 | CCS3 | — |
| 3 | DC | CONN1.17, JP1.3, JP2.3, JP4.3, RPI1.29 (GPIO5) |
| 9 | GND | C1.1, JP1.11, JP2.11, JP4.9, JP7.1, JP7.2, JP7.3, JP10.1, JP10.2, JP10.3, JP10.4, RPI1.14 (GND) and 9 more in the pin evidence |
| 1 | LITE3 | — |
| 4 | RST | CONN1.18, JP1.4, JP2.4, JP4.4, RPI1.31 (GPIO6) |
| 5 | SPI0_CE0 | CONN1.15, JP1.5, RPI1.24 (#SPI_CE0) |
| 7 | SPI0_MISO | CONN1.13, JP1.7, RPI1.21 (SPI_MISO) |
| 6 | SPI0_MOSI | CONN1.12, JP1.1, RPI1.19 (SPI_MOSI) |
| 8 | SPI0_SCLK | CONN1.14, JP1.2, RPI1.23 (SPI_SCLK) |

## JP4 · Display 4

SPI1 CE2 selects this panel. DC and RST are common. Check the local 3V contact.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | 3V-4 | — |
| 11 | 5.0V | JP1.10, JP2.10, JP3.11, JP5.1, JP5.2, JP5.3, RPI1.2 (5.0V), RPI1.4 (5.0V) |
| 2 | CCS4 | — |
| 3 | DC | CONN1.17, JP1.3, JP2.3, JP3.3, RPI1.29 (GPIO5) |
| 9 | GND | C1.1, JP1.11, JP2.11, JP3.9, JP7.1, JP7.2, JP7.3, JP10.1, JP10.2, JP10.3, JP10.4, RPI1.14 (GND) and 9 more in the pin evidence |
| 1 | LITE4 | — |
| 4 | RST | CONN1.18, JP1.4, JP2.4, JP3.4, RPI1.31 (GPIO6) |
| 5 | SPI1_CE2 | CONN1.20, JP2.5, RPI1.36 (GPIO16) |
| 7 | SPI1_MISO | CONN1.21, JP2.7, RPI1.35 (GPIO19) |
| 6 | SPI1_MOSI | CONN1.22, JP2.1, RPI1.38 (GPIO20) |
| 8 | SPI1_SCLK | CONN1.23, JP2.2, RPI1.40 (GPIO21) |

## CONN1 · Host fanout

SCL and SDA reach U1. SPI0, TXD, RXD, ALERT and control lines share RPI1.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 19 | ALERT | R4.2, RPI1.33 (GPIO13), U1.2 (ALERT) |
| 17 | DC | JP1.3, JP2.3, JP3.3, JP4.3, RPI1.29 (GPIO5) |
| 5 | GPIO4 | RPI1.7 (GPIO4) |
| 16 | GPIO7 | RPI1.26 (#SPI_CE1) |
| 25 | GPIO12 | RPI1.32 (GPIO12) |
| 6 | GPIO17 | RPI1.11 (GPIO17) |
| 7 | GPIO18 | RPI1.12 (GPIO18) |
| 9 | GPIO22 | RPI1.15 (GPIO22) |
| 10 | GPIO23 | RPI1.16 (GPIO23) |
| 11 | GPIO24 | RPI1.18 (GPIO24) |
| 24 | GPIO26 | RPI1.37 (GPIO26) |
| 8 | GPIO27 | RPI1.13 (GPIO27) |
| 18 | RST | JP1.4, JP2.4, JP3.4, JP4.4, RPI1.31 (GPIO6) |
| 4 | RXD | RPI1.10 (RXD) |
| 1 | SCL | RPI1.5 (SCL), U1.10 (SCL) |
| 2 | SDA | RPI1.3 (SDA), U1.9 (SDA) |
| 15 | SPI0_CE0 | JP1.5, JP3.5, RPI1.24 (#SPI_CE0) |
| 13 | SPI0_MISO | JP1.7, JP3.7, RPI1.21 (SPI_MISO) |
| 12 | SPI0_MOSI | JP1.1, JP3.6, RPI1.19 (SPI_MOSI) |
| 14 | SPI0_SCLK | JP1.2, JP3.8, RPI1.23 (SPI_SCLK) |
| 20 | SPI1_CE2 | JP2.5, JP4.5, RPI1.36 (GPIO16) |
| 21 | SPI1_MISO | JP2.7, JP4.7, RPI1.35 (GPIO19) |
| 22 | SPI1_MOSI | JP2.1, JP4.6, RPI1.38 (GPIO20) |
| 23 | SPI1_SCLK | JP2.2, JP4.8, RPI1.40 (GPIO21) |
| 3 | TXD | RPI1.8 (TXD) |

## JP5 · 5.0V row

All positions share 5.0V on RPI1.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5.0V | JP1.10, JP2.10, JP3.11, JP4.11, RPI1.2 (5.0V), RPI1.4 (5.0V) |
| 2 | 5.0V | JP1.10, JP2.10, JP3.11, JP4.11, RPI1.2 (5.0V), RPI1.4 (5.0V) |
| 3 | 5.0V | JP1.10, JP2.10, JP3.11, JP4.11, RPI1.2 (5.0V), RPI1.4 (5.0V) |

## JP6 · 3.3V row

All positions share 3.3V on RPI1.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.2, JP8.1, JP8.2, JP8.3, JP8.4, R4.1, RPI1.1 (3.3V), RPI1.17 (3.3V), U1.8 (VDD) |
| 2 | 3.3V | C1.2, JP8.1, JP8.2, JP8.3, JP8.4, R4.1, RPI1.1 (3.3V), RPI1.17 (3.3V), U1.8 (VDD) |
| 3 | 3.3V | C1.2, JP8.1, JP8.2, JP8.3, JP8.4, R4.1, RPI1.1 (3.3V), RPI1.17 (3.3V), U1.8 (VDD) |

## JP7 · GND row

All positions share GND on RPI1.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.1, JP1.11, JP2.11, JP3.9, JP4.9, JP10.1, JP10.2, JP10.3, JP10.4, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND) and 7 more in the pin evidence |
| 2 | GND | C1.1, JP1.11, JP2.11, JP3.9, JP4.9, JP10.1, JP10.2, JP10.3, JP10.4, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND) and 7 more in the pin evidence |
| 3 | GND | C1.1, JP1.11, JP2.11, JP3.9, JP4.9, JP10.1, JP10.2, JP10.3, JP10.4, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND) and 7 more in the pin evidence |

## JP10 · GND row

All positions share GND on RPI1.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.1, JP1.11, JP2.11, JP3.9, JP4.9, JP7.1, JP7.2, JP7.3, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND) and 6 more in the pin evidence |
| 2 | GND | C1.1, JP1.11, JP2.11, JP3.9, JP4.9, JP7.1, JP7.2, JP7.3, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND) and 6 more in the pin evidence |
| 3 | GND | C1.1, JP1.11, JP2.11, JP3.9, JP4.9, JP7.1, JP7.2, JP7.3, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND) and 6 more in the pin evidence |
| 4 | GND | C1.1, JP1.11, JP2.11, JP3.9, JP4.9, JP7.1, JP7.2, JP7.3, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND) and 6 more in the pin evidence |

## JP8 · 3.3V row

All positions share 3.3V on RPI1.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.2, JP6.1, JP6.2, JP6.3, R4.1, RPI1.1 (3.3V), RPI1.17 (3.3V), U1.8 (VDD) |
| 2 | 3.3V | C1.2, JP6.1, JP6.2, JP6.3, R4.1, RPI1.1 (3.3V), RPI1.17 (3.3V), U1.8 (VDD) |
| 3 | 3.3V | C1.2, JP6.1, JP6.2, JP6.3, R4.1, RPI1.1 (3.3V), RPI1.17 (3.3V), U1.8 (VDD) |
| 4 | 3.3V | C1.2, JP6.1, JP6.2, JP6.3, R4.1, RPI1.1 (3.3V), RPI1.17 (3.3V), U1.8 (VDD) |

## JP9 · ADC inputs

Pins 1 through 4 feed AIN0 through AIN3 on U1.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | AIN0 | U1.4 (AIN0) |
| 2 | AIN1 | U1.5 (AIN1) |
| 3 | AIN2 | U1.6 (AIN2) |
| 4 | AIN3 | U1.7 (AIN3) |

## RPI1 · Pi interface

SPI0 and SPI1 feed the panels. I²C reaches the ADC. TXD and RXD pass through CONN1.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.2, JP6.1, JP6.2, JP6.3, JP8.1, JP8.2, JP8.3, JP8.4, R4.1, U1.8 (VDD) |
| 17 | 3.3V | C1.2, JP6.1, JP6.2, JP6.3, JP8.1, JP8.2, JP8.3, JP8.4, R4.1, U1.8 (VDD) |
| 2 | 5.0V | JP1.10, JP2.10, JP3.11, JP4.11, JP5.1, JP5.2, JP5.3 |
| 4 | 5.0V | JP1.10, JP2.10, JP3.11, JP4.11, JP5.1, JP5.2, JP5.3 |
| 33 | ALERT | CONN1.19, R4.2, U1.2 (ALERT) |
| 29 | DC | CONN1.17, JP1.3, JP2.3, JP3.3, JP4.3 |
| 28 | EECLK | — |
| 27 | EEDATA | — |
| 14 | GND | C1.1, JP1.11, JP2.11, JP3.9, JP4.9, JP7.1, JP7.2, JP7.3, JP10.1, JP10.2, JP10.3, JP10.4 and 2 more in the pin evidence |
| 20 | GND | C1.1, JP1.11, JP2.11, JP3.9, JP4.9, JP7.1, JP7.2, JP7.3, JP10.1, JP10.2, JP10.3, JP10.4 and 2 more in the pin evidence |
| 25 | GND | C1.1, JP1.11, JP2.11, JP3.9, JP4.9, JP7.1, JP7.2, JP7.3, JP10.1, JP10.2, JP10.3, JP10.4 and 2 more in the pin evidence |
| 30 | GND | C1.1, JP1.11, JP2.11, JP3.9, JP4.9, JP7.1, JP7.2, JP7.3, JP10.1, JP10.2, JP10.3, JP10.4 and 2 more in the pin evidence |
| 34 | GND | C1.1, JP1.11, JP2.11, JP3.9, JP4.9, JP7.1, JP7.2, JP7.3, JP10.1, JP10.2, JP10.3, JP10.4 and 2 more in the pin evidence |
| 39 | GND | C1.1, JP1.11, JP2.11, JP3.9, JP4.9, JP7.1, JP7.2, JP7.3, JP10.1, JP10.2, JP10.3, JP10.4 and 2 more in the pin evidence |
| 6 | GND | C1.1, JP1.11, JP2.11, JP3.9, JP4.9, JP7.1, JP7.2, JP7.3, JP10.1, JP10.2, JP10.3, JP10.4 and 2 more in the pin evidence |
| 9 | GND | C1.1, JP1.11, JP2.11, JP3.9, JP4.9, JP7.1, JP7.2, JP7.3, JP10.1, JP10.2, JP10.3, JP10.4 and 2 more in the pin evidence |
| 7 | GPIO4 | CONN1.5 |
| 26 | GPIO7 | CONN1.16 |
| 32 | GPIO12 | CONN1.25 |
| 11 | GPIO17 | CONN1.6 |
| 12 | GPIO18 | CONN1.7 |
| 15 | GPIO22 | CONN1.9 |
| 16 | GPIO23 | CONN1.10 |
| 18 | GPIO24 | CONN1.11 |
| 22 | GPIO25 | — |
| 37 | GPIO26 | CONN1.24 |
| 13 | GPIO27 | CONN1.8 |
| 31 | RST | CONN1.18, JP1.4, JP2.4, JP3.4, JP4.4 |
| 10 | RXD | CONN1.4 |
| 5 | SCL | CONN1.1, U1.10 (SCL) |
| 3 | SDA | CONN1.2, U1.9 (SDA) |
| 24 | SPI0_CE0 | CONN1.15, JP1.5, JP3.5 |
| 21 | SPI0_MISO | CONN1.13, JP1.7, JP3.7 |
| 19 | SPI0_MOSI | CONN1.12, JP1.1, JP3.6 |
| 23 | SPI0_SCLK | CONN1.14, JP1.2, JP3.8 |
| 36 | SPI1_CE2 | CONN1.20, JP2.5, JP4.5 |
| 35 | SPI1_MISO | CONN1.21, JP2.7, JP4.7 |
| 38 | SPI1_MOSI | CONN1.22, JP2.1, JP4.6 |
| 40 | SPI1_SCLK | CONN1.23, JP2.2, JP4.8 |
| 8 | TXD | CONN1.3 |

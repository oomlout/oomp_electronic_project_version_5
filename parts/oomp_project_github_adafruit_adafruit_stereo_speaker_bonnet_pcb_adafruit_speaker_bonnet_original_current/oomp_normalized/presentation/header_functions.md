# Adafruit Speaker Bonnet Original · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## CONN1 · Audio and host

BCLK, LRCLK and DIN share both amplifiers. SPI, RXD, TXD, SCL and SDA pass from RPI1.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | BCLK | LEFT0.16 (BCLK), RIGHT0.16 (BCLK), RPI1.12 (GPIO18) |
| 25 | DIN | LEFT0.1 (DIN), RIGHT0.1 (DIN), RPI1.40 (GPIO21) |
| 5 | GPIO4 | RPI1.7 (GPIO4) |
| 18 | GPIO5 | RPI1.29 (GPIO5) |
| 19 | GPIO6 | RPI1.31 (GPIO6) |
| 20 | GPIO12 | RPI1.32 (GPIO12) |
| 21 | GPIO13 | RPI1.33 (GPIO13) |
| 22 | GPIO16 | RPI1.36 (GPIO16) |
| 6 | GPIO17 | RPI1.11 (GPIO17) |
| 24 | GPIO20 | RPI1.38 (GPIO20) |
| 9 | GPIO22 | RPI1.15 (GPIO22) |
| 10 | GPIO23 | RPI1.16 (GPIO23) |
| 11 | GPIO24 | RPI1.18 (GPIO24) |
| 12 | GPIO25 | RPI1.22 (GPIO25) |
| 8 | GPIO27 | RPI1.13 (GPIO27) |
| 23 | LRCLK | LEFT0.14 (LRCLK), RIGHT0.14 (LRCLK), RPI1.35 (GPIO19) |
| 4 | RXD | RPI1.10 (RXD) |
| 2 | SCL | RPI1.5 (SCL) |
| 1 | SDA | RPI1.3 (SDA) |
| 16 | SPI_CE0 | RPI1.24 (#SPI_CE0) |
| 17 | SPI_CE1 | RPI1.26 (#SPI_CE1) |
| 14 | SPI_MISO | RPI1.21 (SPI_MISO) |
| 13 | SPI_MOSI | RPI1.19 (SPI_MOSI) |
| 15 | SPI_SCLK | RPI1.23 (SPI_SCLK) |
| 3 | TXD | RPI1.8 (TXD) |

## JP2 · 5.0V taps

All assigned contacts share 5.0V.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5.0V | C1.1, C2.1, C3.1, C6.1, C9.1, C10.1, LEFT0.4 (~{SD_MODE}), LEFT0.7 (VDD), LEFT0.8 (VDD), R1.2, R2.2, RIGHT0.7 (VDD) and 4 more in the pin evidence |
| 2 | 5.0V | C1.1, C2.1, C3.1, C6.1, C9.1, C10.1, LEFT0.4 (~{SD_MODE}), LEFT0.7 (VDD), LEFT0.8 (VDD), R1.2, R2.2, RIGHT0.7 (VDD) and 4 more in the pin evidence |
| 3 | 5.0V | C1.1, C2.1, C3.1, C6.1, C9.1, C10.1, LEFT0.4 (~{SD_MODE}), LEFT0.7 (VDD), LEFT0.8 (VDD), R1.2, R2.2, RIGHT0.7 (VDD) and 4 more in the pin evidence |

## JP4 · 3.3V taps

All assigned contacts share 3.3V.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | RPI1.1 (3.3V), RPI1.17 (3.3V) |
| 2 | 3.3V | RPI1.1 (3.3V), RPI1.17 (3.3V) |
| 3 | 3.3V | RPI1.1 (3.3V), RPI1.17 (3.3V) |

## JP5 · GND taps

All assigned contacts share GND.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, LEFT0.11 (GND), LEFT0.15 (GND) and 14 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, LEFT0.11 (GND), LEFT0.15 (GND) and 14 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, LEFT0.11 (GND), LEFT0.15 (GND) and 14 more in the pin evidence |

## RPI1 · Pi interface

BCLK, LRCLK and DIN feed both amplifiers. SPI, UART and I²C also reach CONN1.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | JP4.1, JP4.2, JP4.3 |
| 17 | 3.3V | JP4.1, JP4.2, JP4.3 |
| 2 | 5.0V | C1.1, C2.1, C3.1, C6.1, C9.1, C10.1, JP2.1, JP2.2, JP2.3, LEFT0.4 (~{SD_MODE}), LEFT0.7 (VDD), LEFT0.8 (VDD) and 5 more in the pin evidence |
| 4 | 5.0V | C1.1, C2.1, C3.1, C6.1, C9.1, C10.1, JP2.1, JP2.2, JP2.3, LEFT0.4 (~{SD_MODE}), LEFT0.7 (VDD), LEFT0.8 (VDD) and 5 more in the pin evidence |
| 12 | BCLK | CONN1.7, LEFT0.16 (BCLK), RIGHT0.16 (BCLK) |
| 40 | DIN | CONN1.25, LEFT0.1 (DIN), RIGHT0.1 (DIN) |
| 28 | EECLK | — |
| 27 | EEDATA | — |
| 14 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, JP5.1, JP5.2 and 9 more in the pin evidence |
| 20 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, JP5.1, JP5.2 and 9 more in the pin evidence |
| 25 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, JP5.1, JP5.2 and 9 more in the pin evidence |
| 30 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, JP5.1, JP5.2 and 9 more in the pin evidence |
| 34 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, JP5.1, JP5.2 and 9 more in the pin evidence |
| 39 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, JP5.1, JP5.2 and 9 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, JP5.1, JP5.2 and 9 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, C10.2, JP5.1, JP5.2 and 9 more in the pin evidence |
| 7 | GPIO4 | CONN1.5 |
| 29 | GPIO5 | CONN1.18 |
| 31 | GPIO6 | CONN1.19 |
| 32 | GPIO12 | CONN1.20 |
| 33 | GPIO13 | CONN1.21 |
| 36 | GPIO16 | CONN1.22 |
| 11 | GPIO17 | CONN1.6 |
| 38 | GPIO20 | CONN1.24 |
| 15 | GPIO22 | CONN1.9 |
| 16 | GPIO23 | CONN1.10 |
| 18 | GPIO24 | CONN1.11 |
| 22 | GPIO25 | CONN1.12 |
| 37 | GPIO26 | — |
| 13 | GPIO27 | CONN1.8 |
| 35 | LRCLK | CONN1.23, LEFT0.14 (LRCLK), RIGHT0.14 (LRCLK) |
| 10 | RXD | CONN1.4 |
| 5 | SCL | CONN1.2 |
| 3 | SDA | CONN1.1 |
| 24 | SPI_CE0 | CONN1.16 |
| 26 | SPI_CE1 | CONN1.17 |
| 21 | SPI_MISO | CONN1.14 |
| 19 | SPI_MOSI | CONN1.13 |
| 23 | SPI_SCLK | CONN1.15 |
| 8 | TXD | CONN1.3 |

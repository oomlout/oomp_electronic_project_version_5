# Adafruit Ultimate GPS HAT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## CONN1 · Pi buses and GPIO

SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GPIO4 | RPI1.7 (GPIO4), SJ2.1 |
| 18 | GPIO5 | RPI1.29 (GPIO5) |
| 19 | GPIO6 | RPI1.31 (GPIO6) |
| 20 | GPIO12 | RPI1.32 (GPIO12) |
| 21 | GPIO13 | RPI1.33 (GPIO13) |
| 22 | GPIO16 | RPI1.36 (GPIO16) |
| 6 | GPIO17 | RPI1.11 (GPIO17) |
| 7 | GPIO18 | RPI1.12 (GPIO18) |
| 23 | GPIO19 | RPI1.35 (GPIO19) |
| 24 | GPIO20 | RPI1.38 (GPIO20) |
| 25 | GPIO21 | RPI1.40 (GPIO21) |
| 9 | GPIO22 | RPI1.15 (GPIO22) |
| 10 | GPIO23 | RPI1.16 (GPIO23) |
| 11 | GPIO24 | RPI1.18 (GPIO24) |
| 12 | GPIO25 | RPI1.22 (GPIO25) |
| 8 | GPIO27 | RPI1.13 (GPIO27) |
| 4 | RXD | RPI1.10 (RXD), U2.P$9 (TX) |
| 2 | SCL | RPI1.5 (SCL) |
| 1 | SDA | RPI1.3 (SDA) |
| 16 | SPI_CE0 | RPI1.24 (#SPI_CE0) |
| 17 | SPI_CE1 | RPI1.26 (#SPI_CE1) |
| 14 | SPI_MISO | RPI1.21 (SPI_MISO) |
| 13 | SPI_MOSI | RPI1.19 (SPI_MOSI) |
| 15 | SPI_SCLK | RPI1.23 (SPI_SCLK) |
| 3 | TXD | RPI1.8 (TXD), U2.P$10 (RX) |

## JP1 · PPS timing

1PPS reaches the GPS module and SJ2.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 1PPS | SJ2.2, U2.P$13 (1PPS) |

## RPI1 · Pi GPS serial

RXD and TXD serve the GPS module. SJ2 can connect 1PPS to GPIO4.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/host/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | FB1.1 (P$1), R1.2, R2.2, R3.2, U1.8 (VCC) |
| 17 | 3.3V | FB1.1 (P$1), R1.2, R2.2, R3.2, U1.8 (VCC) |
| 2 | 5.0V | — |
| 4 | 5.0V | — |
| 28 | EECLK | R2.1, U1.6 (SCL) |
| 27 | EEDATA | R1.1, U1.5 (SDA) |
| 14 | GND | B1.-, C1.2, C2.2, R4.1, SJ1.1, U$20.P$1 (GND), U$20.P$2 (GND), U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U2.P$12 (GND) and 3 more in the pin evidence |
| 20 | GND | B1.-, C1.2, C2.2, R4.1, SJ1.1, U$20.P$1 (GND), U$20.P$2 (GND), U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U2.P$12 (GND) and 3 more in the pin evidence |
| 25 | GND | B1.-, C1.2, C2.2, R4.1, SJ1.1, U$20.P$1 (GND), U$20.P$2 (GND), U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U2.P$12 (GND) and 3 more in the pin evidence |
| 30 | GND | B1.-, C1.2, C2.2, R4.1, SJ1.1, U$20.P$1 (GND), U$20.P$2 (GND), U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U2.P$12 (GND) and 3 more in the pin evidence |
| 34 | GND | B1.-, C1.2, C2.2, R4.1, SJ1.1, U$20.P$1 (GND), U$20.P$2 (GND), U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U2.P$12 (GND) and 3 more in the pin evidence |
| 39 | GND | B1.-, C1.2, C2.2, R4.1, SJ1.1, U$20.P$1 (GND), U$20.P$2 (GND), U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U2.P$12 (GND) and 3 more in the pin evidence |
| 6 | GND | B1.-, C1.2, C2.2, R4.1, SJ1.1, U$20.P$1 (GND), U$20.P$2 (GND), U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U2.P$12 (GND) and 3 more in the pin evidence |
| 9 | GND | B1.-, C1.2, C2.2, R4.1, SJ1.1, U$20.P$1 (GND), U$20.P$2 (GND), U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U2.P$12 (GND) and 3 more in the pin evidence |
| 7 | GPIO4 | CONN1.5, SJ2.1 |
| 29 | GPIO5 | CONN1.18 |
| 31 | GPIO6 | CONN1.19 |
| 32 | GPIO12 | CONN1.20 |
| 33 | GPIO13 | CONN1.21 |
| 36 | GPIO16 | CONN1.22 |
| 11 | GPIO17 | CONN1.6 |
| 12 | GPIO18 | CONN1.7 |
| 35 | GPIO19 | CONN1.23 |
| 38 | GPIO20 | CONN1.24 |
| 40 | GPIO21 | CONN1.25 |
| 15 | GPIO22 | CONN1.9 |
| 16 | GPIO23 | CONN1.10 |
| 18 | GPIO24 | CONN1.11 |
| 22 | GPIO25 | CONN1.12 |
| 37 | GPIO26 | — |
| 13 | GPIO27 | CONN1.8 |
| 10 | RXD | CONN1.4, U2.P$9 (TX) |
| 5 | SCL | CONN1.2 |
| 3 | SDA | CONN1.1 |
| 24 | SPI_CE0 | CONN1.16 |
| 26 | SPI_CE1 | CONN1.17 |
| 21 | SPI_MISO | CONN1.14 |
| 19 | SPI_MOSI | CONN1.13 |
| 23 | SPI_SCLK | CONN1.15 |
| 8 | TXD | CONN1.3, U2.P$10 (RX) |

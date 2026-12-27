# Adafruit Cyber Deck Bonnet · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## RPI2 · Pi interface

SPI and UART pass between Pi rows. I²C reaches QT. GPIO18 and GPIO13 feed the two JST branches.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | CONN1.2 (V+), CONN3.2 (V+), RPI1.1 (3.3V), SJ1.3 |
| S1 | 3.3V | CONN1.2 (V+), CONN3.2 (V+), RPI1.1 (3.3V), SJ1.3 |
| 17 | 3.3V@1 | RPI1.17 (3.3V) |
| S17 | 3.3V@1 | RPI1.17 (3.3V) |
| 2 | 5.0V | RPI1.2 (5.0V), RPI1.4 (5.0V), SJ1.1 |
| 4 | 5.0V | RPI1.2 (5.0V), RPI1.4 (5.0V), SJ1.1 |
| S2 | 5.0V | RPI1.2 (5.0V), RPI1.4 (5.0V), SJ1.1 |
| S4 | 5.0V | RPI1.2 (5.0V), RPI1.4 (5.0V), SJ1.1 |
| 28 | EECLK | RPI1.28 (EECLK) |
| S28 | EECLK | RPI1.28 (EECLK) |
| 27 | EEDATA | RPI1.27 (EEDATA) |
| S27 | EEDATA | RPI1.27 (EEDATA) |
| 14 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 4 more in the pin evidence |
| 20 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 4 more in the pin evidence |
| 25 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 4 more in the pin evidence |
| 30 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 4 more in the pin evidence |
| 34 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 4 more in the pin evidence |
| 39 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 4 more in the pin evidence |
| 6 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 4 more in the pin evidence |
| 9 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 4 more in the pin evidence |
| S14 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 4 more in the pin evidence |
| S20 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 4 more in the pin evidence |
| S25 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 4 more in the pin evidence |
| S30 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 4 more in the pin evidence |
| S34 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 4 more in the pin evidence |
| S39 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 4 more in the pin evidence |
| S6 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 4 more in the pin evidence |
| S9 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND) and 4 more in the pin evidence |
| 7 | GPIO4 | RPI1.7 (GPIO4) |
| S7 | GPIO4 | RPI1.7 (GPIO4) |
| 29 | GPIO5 | RPI1.29 (GPIO5) |
| S29 | GPIO5 | RPI1.29 (GPIO5) |
| 31 | GPIO6 | RPI1.31 (GPIO6) |
| S31 | GPIO6 | RPI1.31 (GPIO6) |
| 32 | GPIO12 | RPI1.32 (GPIO12) |
| S32 | GPIO12 | RPI1.32 (GPIO12) |
| 33 | GPIO13 | D2.C, R8.2, RPI1.33 (GPIO13) |
| S33 | GPIO13 | D2.C, R8.2, RPI1.33 (GPIO13) |
| 36 | GPIO16 | RPI1.36 (GPIO16) |
| S36 | GPIO16 | RPI1.36 (GPIO16) |
| 11 | GPIO17 | RPI1.11 (GPIO17) |
| S11 | GPIO17 | RPI1.11 (GPIO17) |
| 12 | GPIO18 | D1.C, R7.2, RPI1.12 (GPIO18) |
| S12 | GPIO18 | D1.C, R7.2, RPI1.12 (GPIO18) |
| 35 | GPIO19 | RPI1.35 (GPIO19) |
| S35 | GPIO19 | RPI1.35 (GPIO19) |
| 38 | GPIO20 | RPI1.38 (GPIO20) |
| S38 | GPIO20 | RPI1.38 (GPIO20) |
| 40 | GPIO21 | RPI1.40 (GPIO21) |
| S40 | GPIO21 | RPI1.40 (GPIO21) |
| 15 | GPIO22 | RPI1.15 (GPIO22) |
| S15 | GPIO22 | RPI1.15 (GPIO22) |
| 16 | GPIO23 | RPI1.16 (GPIO23) |
| S16 | GPIO23 | RPI1.16 (GPIO23) |
| 18 | GPIO24 | RPI1.18 (GPIO24) |
| S18 | GPIO24 | RPI1.18 (GPIO24) |
| 22 | GPIO25 | RPI1.22 (GPIO25) |
| S22 | GPIO25 | RPI1.22 (GPIO25) |
| 37 | GPIO26 | RPI1.37 (GPIO26) |
| S37 | GPIO26 | RPI1.37 (GPIO26) |
| 13 | GPIO27 | RPI1.13 (GPIO27) |
| S13 | GPIO27 | RPI1.13 (GPIO27) |
| 10 | RXD | RPI1.10 (RXD) |
| S10 | RXD | RPI1.10 (RXD) |
| 5 | SCL | CONN1.4 (SCL), CONN3.4 (SCL), RPI1.5 (SCL) |
| S5 | SCL | CONN1.4 (SCL), CONN3.4 (SCL), RPI1.5 (SCL) |
| 3 | SDA | CONN1.3 (SDA), CONN3.3 (SDA), RPI1.3 (SDA) |
| S3 | SDA | CONN1.3 (SDA), CONN3.3 (SDA), RPI1.3 (SDA) |
| 24 | SPI_CE0 | RPI1.24 (#SPI_CE0) |
| S24 | SPI_CE0 | RPI1.24 (#SPI_CE0) |
| 26 | SPI_CE1 | RPI1.26 (#SPI_CE1) |
| S26 | SPI_CE1 | RPI1.26 (#SPI_CE1) |
| 21 | SPI_MISO | RPI1.21 (SPI_MISO) |
| S21 | SPI_MISO | RPI1.21 (SPI_MISO) |
| 19 | SPI_MOSI | RPI1.19 (SPI_MOSI) |
| S19 | SPI_MOSI | RPI1.19 (SPI_MOSI) |
| 23 | SPI_SCLK | RPI1.23 (SPI_SCLK) |
| S23 | SPI_SCLK | RPI1.23 (SPI_SCLK) |
| 8 | TXD | RPI1.8 (TXD) |
| S8 | TXD | RPI1.8 (TXD) |

## RPI1 · Pi interface

SPI and UART pass between Pi rows. I²C reaches QT. GPIO18 and GPIO13 feed the two JST branches.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | CONN1.2 (V+), CONN3.2 (V+), RPI2.1 (3.3V), RPI2.S1 (3.3V), SJ1.3 |
| 17 | 3.3V@1 | RPI2.17 (3.3V), RPI2.S17 (3.3V) |
| 2 | 5.0V | RPI2.2 (5.0V), RPI2.4 (5.0V), RPI2.S2 (5.0V), RPI2.S4 (5.0V), SJ1.1 |
| 4 | 5.0V | RPI2.2 (5.0V), RPI2.4 (5.0V), RPI2.S2 (5.0V), RPI2.S4 (5.0V), SJ1.1 |
| 28 | EECLK | RPI2.28 (EECLK), RPI2.S28 (EECLK) |
| 27 | EEDATA | RPI2.27 (EEDATA), RPI2.S27 (EEDATA) |
| 14 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI2.14 (GND), RPI2.20 (GND), RPI2.25 (GND), RPI2.30 (GND), RPI2.34 (GND) and 12 more in the pin evidence |
| 20 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI2.14 (GND), RPI2.20 (GND), RPI2.25 (GND), RPI2.30 (GND), RPI2.34 (GND) and 12 more in the pin evidence |
| 25 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI2.14 (GND), RPI2.20 (GND), RPI2.25 (GND), RPI2.30 (GND), RPI2.34 (GND) and 12 more in the pin evidence |
| 30 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI2.14 (GND), RPI2.20 (GND), RPI2.25 (GND), RPI2.30 (GND), RPI2.34 (GND) and 12 more in the pin evidence |
| 34 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI2.14 (GND), RPI2.20 (GND), RPI2.25 (GND), RPI2.30 (GND), RPI2.34 (GND) and 12 more in the pin evidence |
| 39 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI2.14 (GND), RPI2.20 (GND), RPI2.25 (GND), RPI2.30 (GND), RPI2.34 (GND) and 12 more in the pin evidence |
| 6 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI2.14 (GND), RPI2.20 (GND), RPI2.25 (GND), RPI2.30 (GND), RPI2.34 (GND) and 12 more in the pin evidence |
| 9 | GND | C1.2, C34.2, CONN1.1 (GND), CONN3.1 (GND), D1.A, D2.A, NEOPIX0.1, RPI2.14 (GND), RPI2.20 (GND), RPI2.25 (GND), RPI2.30 (GND), RPI2.34 (GND) and 12 more in the pin evidence |
| 7 | GPIO4 | RPI2.7 (GPIO4), RPI2.S7 (GPIO4) |
| 29 | GPIO5 | RPI2.29 (GPIO5), RPI2.S29 (GPIO5) |
| 31 | GPIO6 | RPI2.31 (GPIO6), RPI2.S31 (GPIO6) |
| 32 | GPIO12 | RPI2.32 (GPIO12), RPI2.S32 (GPIO12) |
| 33 | GPIO13 | D2.C, R8.2, RPI2.33 (GPIO13), RPI2.S33 (GPIO13) |
| 36 | GPIO16 | RPI2.36 (GPIO16), RPI2.S36 (GPIO16) |
| 11 | GPIO17 | RPI2.11 (GPIO17), RPI2.S11 (GPIO17) |
| 12 | GPIO18 | D1.C, R7.2, RPI2.12 (GPIO18), RPI2.S12 (GPIO18) |
| 35 | GPIO19 | RPI2.35 (GPIO19), RPI2.S35 (GPIO19) |
| 38 | GPIO20 | RPI2.38 (GPIO20), RPI2.S38 (GPIO20) |
| 40 | GPIO21 | RPI2.40 (GPIO21), RPI2.S40 (GPIO21) |
| 15 | GPIO22 | RPI2.15 (GPIO22), RPI2.S15 (GPIO22) |
| 16 | GPIO23 | RPI2.16 (GPIO23), RPI2.S16 (GPIO23) |
| 18 | GPIO24 | RPI2.18 (GPIO24), RPI2.S18 (GPIO24) |
| 22 | GPIO25 | RPI2.22 (GPIO25), RPI2.S22 (GPIO25) |
| 37 | GPIO26 | RPI2.37 (GPIO26), RPI2.S37 (GPIO26) |
| 13 | GPIO27 | RPI2.13 (GPIO27), RPI2.S13 (GPIO27) |
| 10 | RXD | RPI2.10 (RXD), RPI2.S10 (RXD) |
| 5 | SCL | CONN1.4 (SCL), CONN3.4 (SCL), RPI2.5 (SCL), RPI2.S5 (SCL) |
| 3 | SDA | CONN1.3 (SDA), CONN3.3 (SDA), RPI2.3 (SDA), RPI2.S3 (SDA) |
| 24 | SPI_CE0 | RPI2.24 (#SPI_CE0), RPI2.S24 (#SPI_CE0) |
| 26 | SPI_CE1 | RPI2.26 (#SPI_CE1), RPI2.S26 (#SPI_CE1) |
| 21 | SPI_MISO | RPI2.21 (SPI_MISO), RPI2.S21 (SPI_MISO) |
| 19 | SPI_MOSI | RPI2.19 (SPI_MOSI), RPI2.S19 (SPI_MOSI) |
| 23 | SPI_SCLK | RPI2.23 (SPI_SCLK), RPI2.S23 (SPI_SCLK) |
| 8 | TXD | RPI2.8 (TXD), RPI2.S8 (TXD) |

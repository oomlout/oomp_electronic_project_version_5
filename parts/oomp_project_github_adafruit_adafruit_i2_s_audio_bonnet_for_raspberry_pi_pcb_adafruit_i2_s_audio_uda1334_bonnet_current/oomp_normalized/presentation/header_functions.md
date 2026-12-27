# Adafruit I2 S Audio UDA1334 Bonnet · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · GPIO and clocks

SCL/SDA, SPI and RXD/TXD fan out from Pi. BITCLK and LRCLK reach U1. DATAIN is on JP5.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | BITCLK | RPI1.12 (GPIO18), RPI1.S12 (GPIO18), U1.1 (BCK) |
| 5 | GPIO4 | RPI1.7 (GPIO4), RPI1.S7 (GPIO4) |
| 18 | GPIO5 | RPI1.29 (GPIO5), RPI1.S29 (GPIO5) |
| 19 | GPIO6 | RPI1.31 (GPIO6), RPI1.S31 (GPIO6) |
| 20 | GPIO12 | RPI1.32 (GPIO12), RPI1.S32 (GPIO12) |
| 21 | GPIO13 | RPI1.33 (GPIO13), RPI1.S33 (GPIO13) |
| 22 | GPIO16 | RPI1.36 (GPIO16), RPI1.S36 (GPIO16), SJ2.2 |
| 6 | GPIO17 | RPI1.11 (GPIO17), RPI1.S11 (GPIO17) |
| 9 | GPIO22 | RPI1.15 (GPIO22), RPI1.S15 (GPIO22) |
| 10 | GPIO23 | RPI1.16 (GPIO23), RPI1.S16 (GPIO23) |
| 11 | GPIO24 | RPI1.18 (GPIO24), RPI1.S18 (GPIO24) |
| 12 | GPIO25 | RPI1.22 (GPIO25), RPI1.S22 (GPIO25) |
| 8 | GPIO27 | RPI1.13 (GPIO27), RPI1.S13 (GPIO27) |
| 23 | LRCLK | RPI1.35 (GPIO19), RPI1.S35 (GPIO19), U1.2 (WS) |
| 4 | RXD | RPI1.10 (RXD), RPI1.S10 (RXD) |
| 2 | SCL | RPI1.5 (SCL), RPI1.S5 (SCL) |
| 1 | SDA | RPI1.3 (SDA), RPI1.S3 (SDA) |
| 16 | SPI_CE0 | RPI1.24 (#SPI_CE0), RPI1.S24 (#SPI_CE0) |
| 17 | SPI_CE1 | RPI1.26 (#SPI_CE1), RPI1.S26 (#SPI_CE1) |
| 14 | SPI_MISO | RPI1.21 (SPI_MISO), RPI1.S21 (SPI_MISO) |
| 13 | SPI_MOSI | RPI1.19 (SPI_MOSI), RPI1.S19 (SPI_MOSI) |
| 15 | SPI_SCLK | RPI1.23 (SPI_SCLK), RPI1.S23 (SPI_SCLK) |
| 3 | TXD | RPI1.8 (TXD), RPI1.S8 (TXD) |

## JP1 · GND taps

All assigned contacts share GND.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C3.2, C11.2, C13.2, FB2.2 (P$2), R1.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND) and 16 more in the pin evidence |
| 2 | GND | C3.2, C11.2, C13.2, FB2.2 (P$2), R1.1, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND) and 16 more in the pin evidence |

## JP3 · VDD taps

All assigned contacts share VDD.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VDD | C13.1, FB1.2 (P$2), U2.5 (OUT) |
| 2 | VDD | C13.1, FB1.2 (P$2), U2.5 (OUT) |

## JP5 · Audio data

Pin 2 reaches U1 DATAIN. Pin 1 shares GPIO20.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | DATAIN | RPI1.40 (GPIO21), RPI1.S40 (GPIO21), U1.3 (DATAI) |
| 1 | GPIO20 | RPI1.38 (GPIO20), RPI1.S38 (GPIO20) |

## JP6 · 5.0V taps

All assigned contacts share 5.0V.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5.0V | C11.1, RPI1.2 (5.0V), RPI1.4 (5.0V), RPI1.S2 (5.0V), RPI1.S4 (5.0V), U2.1 (IN), U2.3 (EN) |
| 2 | 5.0V | C11.1, RPI1.2 (5.0V), RPI1.4 (5.0V), RPI1.S2 (5.0V), RPI1.S4 (5.0V), U2.1 (IN), U2.3 (EN) |

## RPI1 · Pi interface

BITCLK, LRCLK and DATAIN reach U1. SPI, I²C and UART also pass to JP4.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3.1, Q1.2 (S), R2.2, U1.4 (VDDD) |
| 17 | 3.3V | C3.1, Q1.2 (S), R2.2, U1.4 (VDDD) |
| S1 | 3.3V | C3.1, Q1.2 (S), R2.2, U1.4 (VDDD) |
| S17 | 3.3V | C3.1, Q1.2 (S), R2.2, U1.4 (VDDD) |
| 2 | 5.0V | C11.1, JP6.1, JP6.2, U2.1 (IN), U2.3 (EN) |
| 4 | 5.0V | C11.1, JP6.1, JP6.2, U2.1 (IN), U2.3 (EN) |
| S2 | 5.0V | C11.1, JP6.1, JP6.2, U2.1 (IN), U2.3 (EN) |
| S4 | 5.0V | C11.1, JP6.1, JP6.2, U2.1 (IN), U2.3 (EN) |
| 12 | BITCLK | JP4.7, U1.1 (BCK) |
| S12 | BITCLK | JP4.7, U1.1 (BCK) |
| 40 | DATAIN | JP5.2, U1.3 (DATAI) |
| S40 | DATAIN | JP5.2, U1.3 (DATAI) |
| 28 | EECLK | — |
| S28 | EECLK | — |
| 27 | EEDATA | — |
| S27 | EEDATA | — |
| 14 | GND | C3.2, C11.2, C13.2, FB2.2 (P$2), JP1.1, JP1.2, R1.1, U1.10 (PLL0), U1.11 (SFOR0), U1.5 (VSSD), U1.6 (SYSCLK/PLL1), U1.7 (SFOR1) and 2 more in the pin evidence |
| 20 | GND | C3.2, C11.2, C13.2, FB2.2 (P$2), JP1.1, JP1.2, R1.1, U1.10 (PLL0), U1.11 (SFOR0), U1.5 (VSSD), U1.6 (SYSCLK/PLL1), U1.7 (SFOR1) and 2 more in the pin evidence |
| 25 | GND | C3.2, C11.2, C13.2, FB2.2 (P$2), JP1.1, JP1.2, R1.1, U1.10 (PLL0), U1.11 (SFOR0), U1.5 (VSSD), U1.6 (SYSCLK/PLL1), U1.7 (SFOR1) and 2 more in the pin evidence |
| 30 | GND | C3.2, C11.2, C13.2, FB2.2 (P$2), JP1.1, JP1.2, R1.1, U1.10 (PLL0), U1.11 (SFOR0), U1.5 (VSSD), U1.6 (SYSCLK/PLL1), U1.7 (SFOR1) and 2 more in the pin evidence |
| 34 | GND | C3.2, C11.2, C13.2, FB2.2 (P$2), JP1.1, JP1.2, R1.1, U1.10 (PLL0), U1.11 (SFOR0), U1.5 (VSSD), U1.6 (SYSCLK/PLL1), U1.7 (SFOR1) and 2 more in the pin evidence |
| 39 | GND | C3.2, C11.2, C13.2, FB2.2 (P$2), JP1.1, JP1.2, R1.1, U1.10 (PLL0), U1.11 (SFOR0), U1.5 (VSSD), U1.6 (SYSCLK/PLL1), U1.7 (SFOR1) and 2 more in the pin evidence |
| 6 | GND | C3.2, C11.2, C13.2, FB2.2 (P$2), JP1.1, JP1.2, R1.1, U1.10 (PLL0), U1.11 (SFOR0), U1.5 (VSSD), U1.6 (SYSCLK/PLL1), U1.7 (SFOR1) and 2 more in the pin evidence |
| 9 | GND | C3.2, C11.2, C13.2, FB2.2 (P$2), JP1.1, JP1.2, R1.1, U1.10 (PLL0), U1.11 (SFOR0), U1.5 (VSSD), U1.6 (SYSCLK/PLL1), U1.7 (SFOR1) and 2 more in the pin evidence |
| S14 | GND | C3.2, C11.2, C13.2, FB2.2 (P$2), JP1.1, JP1.2, R1.1, U1.10 (PLL0), U1.11 (SFOR0), U1.5 (VSSD), U1.6 (SYSCLK/PLL1), U1.7 (SFOR1) and 2 more in the pin evidence |
| S20 | GND | C3.2, C11.2, C13.2, FB2.2 (P$2), JP1.1, JP1.2, R1.1, U1.10 (PLL0), U1.11 (SFOR0), U1.5 (VSSD), U1.6 (SYSCLK/PLL1), U1.7 (SFOR1) and 2 more in the pin evidence |
| S25 | GND | C3.2, C11.2, C13.2, FB2.2 (P$2), JP1.1, JP1.2, R1.1, U1.10 (PLL0), U1.11 (SFOR0), U1.5 (VSSD), U1.6 (SYSCLK/PLL1), U1.7 (SFOR1) and 2 more in the pin evidence |
| S30 | GND | C3.2, C11.2, C13.2, FB2.2 (P$2), JP1.1, JP1.2, R1.1, U1.10 (PLL0), U1.11 (SFOR0), U1.5 (VSSD), U1.6 (SYSCLK/PLL1), U1.7 (SFOR1) and 2 more in the pin evidence |
| S34 | GND | C3.2, C11.2, C13.2, FB2.2 (P$2), JP1.1, JP1.2, R1.1, U1.10 (PLL0), U1.11 (SFOR0), U1.5 (VSSD), U1.6 (SYSCLK/PLL1), U1.7 (SFOR1) and 2 more in the pin evidence |
| S39 | GND | C3.2, C11.2, C13.2, FB2.2 (P$2), JP1.1, JP1.2, R1.1, U1.10 (PLL0), U1.11 (SFOR0), U1.5 (VSSD), U1.6 (SYSCLK/PLL1), U1.7 (SFOR1) and 2 more in the pin evidence |
| S6 | GND | C3.2, C11.2, C13.2, FB2.2 (P$2), JP1.1, JP1.2, R1.1, U1.10 (PLL0), U1.11 (SFOR0), U1.5 (VSSD), U1.6 (SYSCLK/PLL1), U1.7 (SFOR1) and 2 more in the pin evidence |
| S9 | GND | C3.2, C11.2, C13.2, FB2.2 (P$2), JP1.1, JP1.2, R1.1, U1.10 (PLL0), U1.11 (SFOR0), U1.5 (VSSD), U1.6 (SYSCLK/PLL1), U1.7 (SFOR1) and 2 more in the pin evidence |
| 7 | GPIO4 | JP4.5 |
| S7 | GPIO4 | JP4.5 |
| 29 | GPIO5 | JP4.18 |
| S29 | GPIO5 | JP4.18 |
| 31 | GPIO6 | JP4.19 |
| S31 | GPIO6 | JP4.19 |
| 32 | GPIO12 | JP4.20 |
| S32 | GPIO12 | JP4.20 |
| 33 | GPIO13 | JP4.21 |
| S33 | GPIO13 | JP4.21 |
| 36 | GPIO16 | JP4.22, SJ2.2 |
| S36 | GPIO16 | JP4.22, SJ2.2 |
| 11 | GPIO17 | JP4.6 |
| S11 | GPIO17 | JP4.6 |
| 38 | GPIO20 | JP5.1 |
| S38 | GPIO20 | JP5.1 |
| 15 | GPIO22 | JP4.9 |
| S15 | GPIO22 | JP4.9 |
| 16 | GPIO23 | JP4.10 |
| S16 | GPIO23 | JP4.10 |
| 18 | GPIO24 | JP4.11 |
| S18 | GPIO24 | JP4.11 |
| 22 | GPIO25 | JP4.12 |
| S22 | GPIO25 | JP4.12 |
| 37 | GPIO26 | — |
| S37 | GPIO26 | — |
| 13 | GPIO27 | JP4.8 |
| S13 | GPIO27 | JP4.8 |
| 35 | LRCLK | JP4.23, U1.2 (WS) |
| S35 | LRCLK | JP4.23, U1.2 (WS) |
| 10 | RXD | JP4.4 |
| S10 | RXD | JP4.4 |
| 5 | SCL | JP4.2 |
| S5 | SCL | JP4.2 |
| 3 | SDA | JP4.1 |
| S3 | SDA | JP4.1 |
| 24 | SPI_CE0 | JP4.16 |
| S24 | SPI_CE0 | JP4.16 |
| 26 | SPI_CE1 | JP4.17 |
| S26 | SPI_CE1 | JP4.17 |
| 21 | SPI_MISO | JP4.14 |
| S21 | SPI_MISO | JP4.14 |
| 19 | SPI_MOSI | JP4.13 |
| S19 | SPI_MOSI | JP4.13 |
| 23 | SPI_SCLK | JP4.15 |
| S23 | SPI_SCLK | JP4.15 |
| 8 | TXD | JP4.3 |
| S8 | TXD | JP4.3 |

# Adafruit 2.2in TFT HAT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Ground access

Shared contacts on GND.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | IC1.1 (GND), JP3.1, Q1.E, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND), RPI1.9 (GND), SJ1.1 and 14 more in the pin evidence |

## JP2 · Power rails

Shared contacts on 5.0V.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5.0V | RPI1.2 (5.0V), RPI1.4 (5.0V), U2.10 (LEDA) |

## JP3 · Ground access

Shared contacts on GND.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | IC1.1 (GND), JP1.1, Q1.E, RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND), RPI1.9 (GND), SJ1.1 and 14 more in the pin evidence |

## JP4 · Power rails

Shared contacts on 3.3V.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | IC1.3 (VDD), R1.2, R2.2, R3.2, R6.2, R10.2, RPI1.1 (3.3V), RPI1.17 (3.3V), U1.8 (VCC), U2.9 (VCC) |

## CONN1 · Pi buses and GPIO

SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GPIO4 | RPI1.7 (GPIO4) |
| 18 | GPIO5 | RPI1.29 (GPIO5) |
| 19 | GPIO6 | RPI1.31 (GPIO6) |
| 20 | GPIO12 | RPI1.32 (GPIO12) |
| 21 | GPIO13 | RPI1.33 (GPIO13) |
| 22 | GPIO16 | RPI1.36 (GPIO16) |
| 6 | GPIO17 | RPI1.11 (GPIO17), SW4.B (S), SW4.B' (S1) |
| 7 | GPIO18 | RPI1.12 (GPIO18), SJ2.1 |
| 23 | GPIO19 | RPI1.35 (GPIO19) |
| 24 | GPIO20 | RPI1.38 (GPIO20) |
| 25 | GPIO21 | RPI1.40 (GPIO21) |
| 9 | GPIO22 | RPI1.15 (GPIO22), SW3.B (S), SW3.B' (S1) |
| 10 | GPIO23 | RPI1.16 (GPIO23), SW2.B (S), SW2.B' (S1) |
| 11 | GPIO24 | RPI1.18 (GPIO24) |
| 8 | GPIO27 | RPI1.13 (GPIO27), SW1.B (S), SW1.B' (S1) |
| 4 | RXD | RPI1.10 (RXD) |
| 2 | SCL | RPI1.5 (SCL) |
| 1 | SDA | RPI1.3 (SDA) |
| 16 | SPI_CE0 | RPI1.24 (#SPI_CE0), U2.5 (CS) |
| 17 | SPI_CE1 | RPI1.26 (#SPI_CE1) |
| 14 | SPI_MISO | RPI1.21 (SPI_MISO), U2.7 (MISO) |
| 13 | SPI_MOSI | RPI1.19 (SPI_MOSI), U2.6 (MOSI) |
| 15 | SPI_SCLK | RPI1.23 (SPI_SCLK), U2.3 (SCK) |
| 12 | TFT_DC | RPI1.22 (GPIO25), U2.4 (D/C) |
| 3 | TXD | RPI1.8 (TXD) |

## RPI1 · Pi TFT control

SPI clock and data share the rows with TFT_DC, chip selects and GPIO.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/host/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | IC1.3 (VDD), JP4.1, R1.2, R2.2, R3.2, R6.2, R10.2, U1.8 (VCC), U2.9 (VCC) |
| 17 | 3.3V | IC1.3 (VDD), JP4.1, R1.2, R2.2, R3.2, R6.2, R10.2, U1.8 (VCC), U2.9 (VCC) |
| 2 | 5.0V | JP2.1, U2.10 (LEDA) |
| 4 | 5.0V | JP2.1, U2.10 (LEDA) |
| 28 | EECLK | R2.1, U1.6 (SCL) |
| 27 | EEDATA | R1.1, U1.5 (SDA) |
| 14 | GND | IC1.1 (GND), JP1.1, JP3.1, Q1.E, SJ1.1, SW1.A (P), SW1.A' (P1), SW2.A (P), SW2.A' (P1), SW3.A (P), SW3.A' (P1), SW4.A (P) and 7 more in the pin evidence |
| 20 | GND | IC1.1 (GND), JP1.1, JP3.1, Q1.E, SJ1.1, SW1.A (P), SW1.A' (P1), SW2.A (P), SW2.A' (P1), SW3.A (P), SW3.A' (P1), SW4.A (P) and 7 more in the pin evidence |
| 25 | GND | IC1.1 (GND), JP1.1, JP3.1, Q1.E, SJ1.1, SW1.A (P), SW1.A' (P1), SW2.A (P), SW2.A' (P1), SW3.A (P), SW3.A' (P1), SW4.A (P) and 7 more in the pin evidence |
| 30 | GND | IC1.1 (GND), JP1.1, JP3.1, Q1.E, SJ1.1, SW1.A (P), SW1.A' (P1), SW2.A (P), SW2.A' (P1), SW3.A (P), SW3.A' (P1), SW4.A (P) and 7 more in the pin evidence |
| 34 | GND | IC1.1 (GND), JP1.1, JP3.1, Q1.E, SJ1.1, SW1.A (P), SW1.A' (P1), SW2.A (P), SW2.A' (P1), SW3.A (P), SW3.A' (P1), SW4.A (P) and 7 more in the pin evidence |
| 39 | GND | IC1.1 (GND), JP1.1, JP3.1, Q1.E, SJ1.1, SW1.A (P), SW1.A' (P1), SW2.A (P), SW2.A' (P1), SW3.A (P), SW3.A' (P1), SW4.A (P) and 7 more in the pin evidence |
| 6 | GND | IC1.1 (GND), JP1.1, JP3.1, Q1.E, SJ1.1, SW1.A (P), SW1.A' (P1), SW2.A (P), SW2.A' (P1), SW3.A (P), SW3.A' (P1), SW4.A (P) and 7 more in the pin evidence |
| 9 | GND | IC1.1 (GND), JP1.1, JP3.1, Q1.E, SJ1.1, SW1.A (P), SW1.A' (P1), SW2.A (P), SW2.A' (P1), SW3.A (P), SW3.A' (P1), SW4.A (P) and 7 more in the pin evidence |
| 7 | GPIO4 | CONN1.5 |
| 29 | GPIO5 | CONN1.18 |
| 31 | GPIO6 | CONN1.19 |
| 32 | GPIO12 | CONN1.20 |
| 33 | GPIO13 | CONN1.21 |
| 36 | GPIO16 | CONN1.22 |
| 11 | GPIO17 | CONN1.6, SW4.B (S), SW4.B' (S1) |
| 12 | GPIO18 | CONN1.7, SJ2.1 |
| 35 | GPIO19 | CONN1.23 |
| 38 | GPIO20 | CONN1.24 |
| 40 | GPIO21 | CONN1.25 |
| 15 | GPIO22 | CONN1.9, SW3.B (S), SW3.B' (S1) |
| 16 | GPIO23 | CONN1.10, SW2.B (S), SW2.B' (S1) |
| 18 | GPIO24 | CONN1.11 |
| 37 | GPIO26 | — |
| 13 | GPIO27 | CONN1.8, SW1.B (S), SW1.B' (S1) |
| 10 | RXD | CONN1.4 |
| 5 | SCL | CONN1.2 |
| 3 | SDA | CONN1.1 |
| 24 | SPI_CE0 | CONN1.16, U2.5 (CS) |
| 26 | SPI_CE1 | CONN1.17 |
| 21 | SPI_MISO | CONN1.14, U2.7 (MISO) |
| 19 | SPI_MOSI | CONN1.13, U2.6 (MOSI) |
| 23 | SPI_SCLK | CONN1.15, U2.3 (SCK) |
| 22 | TFT_DC | CONN1.12, U2.4 (D/C) |
| 8 | TXD | CONN1.3 |

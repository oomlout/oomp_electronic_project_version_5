# Adafruit Arcade Bonnet · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP10 · Arcade switch

Each B1 line reaches the expander with a ground contact.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | B1_0 | B0.1, IC1.17 (GPA0) |
| 2 | GND | B0.2, B1.2, B2.2, B3.2, B4.2, B5.2, C1.2, C2.2, IC1.6 (VSS), IC2.12 (GND), JOY1.1, JP1.1 and 25 more in the pin evidence |

## JP4 · Arcade switch

Each B1 line reaches the expander with a ground contact.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | B1_3 | B3.1, IC1.20 (GPA3) |
| 2 | GND | B0.2, B1.2, B2.2, B3.2, B4.2, B5.2, C1.2, C2.2, IC1.6 (VSS), IC2.12 (GND), JOY1.1, JP1.1 and 25 more in the pin evidence |

## JP6 · Arcade switch

Each B1 line reaches the expander with a ground contact.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | B1_4 | B4.1, IC1.21 (GPA4) |
| 2 | GND | B0.2, B1.2, B2.2, B3.2, B4.2, B5.2, C1.2, C2.2, IC1.6 (VSS), IC2.12 (GND), JOY1.1, JP1.1 and 25 more in the pin evidence |

## JP7 · Arcade switch

Each B1 line reaches the expander with a ground contact.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | B1_5 | B5.1, IC1.22 (GPA5) |
| 2 | GND | B0.2, B1.2, B2.2, B3.2, B4.2, B5.2, C1.2, C2.2, IC1.6 (VSS), IC2.12 (GND), JOY1.1, JP1.1 and 25 more in the pin evidence |

## JP8 · Arcade switch

Each B1 line reaches the expander with a ground contact.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | B1_2 | B2.1, IC1.19 (GPA2) |
| 2 | GND | B0.2, B1.2, B2.2, B3.2, B4.2, B5.2, C1.2, C2.2, IC1.6 (VSS), IC2.12 (GND), JOY1.1, JP1.1 and 25 more in the pin evidence |

## JP9 · Arcade switch

Each B1 line reaches the expander with a ground contact.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | B1_1 | B1.1, IC1.18 (GPA1) |
| 2 | GND | B0.2, B1.2, B2.2, B3.2, B4.2, B5.2, C1.2, C2.2, IC1.6 (VSS), IC2.12 (GND), JOY1.1, JP1.1 and 25 more in the pin evidence |

## CONN1 · Pi signal row

BCLK, LRCLK and DIN serve U1. SCL/SDA, SPI, serial and GPIO share the row.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | BCLK | RPI1.12 (GPIO18), U1.16 (BCLK) |
| 25 | DIN | RPI1.40 (GPIO21), U1.1 (DIN) |
| 5 | GPIO4 | RPI1.7 (GPIO4) |
| 18 | GPIO5 | RPI1.29 (GPIO5) |
| 19 | GPIO6 | RPI1.31 (GPIO6) |
| 20 | GPIO12 | RPI1.32 (GPIO12) |
| 21 | GPIO13 | RPI1.33 (GPIO13) |
| 22 | GPIO16 | RPI1.36 (GPIO16) |
| 6 | GPIO17 | IC1.16 (INTA), R5.2, RPI1.11 (GPIO17) |
| 24 | GPIO20 | RPI1.38 (GPIO20) |
| 9 | GPIO22 | RPI1.15 (GPIO22) |
| 10 | GPIO23 | RPI1.16 (GPIO23) |
| 11 | GPIO24 | RPI1.18 (GPIO24) |
| 12 | GPIO25 | RPI1.22 (GPIO25) |
| 8 | GPIO27 | RPI1.13 (GPIO27) |
| 23 | LRCLK | RPI1.35 (GPIO19), U1.14 (LRCLK) |
| 4 | RXD | RPI1.10 (RXD) |
| 2 | SCL | IC1.8 (SCL), RPI1.5 (SCL) |
| 1 | SDA | IC1.9 (SDA), RPI1.3 (SDA) |
| 16 | SPI_CE0 | RPI1.24 (#SPI_CE0) |
| 17 | SPI_CE1 | RPI1.26 (#SPI_CE1) |
| 14 | SPI_MISO | RPI1.21 (SPI_MISO) |
| 13 | SPI_MOSI | RPI1.19 (SPI_MOSI) |
| 15 | SPI_SCLK | RPI1.23 (SPI_SCLK) |
| 3 | TXD | RPI1.8 (TXD) |

## JP2 · Ground access

Shared contacts on GND.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | B0.2, B1.2, B2.2, B3.2, B4.2, B5.2, C1.2, C2.2, IC1.6 (VSS), IC2.12 (GND), JOY1.1, JP1.1 and 23 more in the pin evidence |
| 2 | GND | B0.2, B1.2, B2.2, B3.2, B4.2, B5.2, C1.2, C2.2, IC1.6 (VSS), IC2.12 (GND), JOY1.1, JP1.1 and 23 more in the pin evidence |
| 3 | GND | B0.2, B1.2, B2.2, B3.2, B4.2, B5.2, C1.2, C2.2, IC1.6 (VSS), IC2.12 (GND), JOY1.1, JP1.1 and 23 more in the pin evidence |

## JP3 · Ground access

Shared contacts on GND.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | B0.2, B1.2, B2.2, B3.2, B4.2, B5.2, C1.2, C2.2, IC1.6 (VSS), IC2.12 (GND), JOY1.1, JP1.1 and 23 more in the pin evidence |
| 2 | GND | B0.2, B1.2, B2.2, B3.2, B4.2, B5.2, C1.2, C2.2, IC1.6 (VSS), IC2.12 (GND), JOY1.1, JP1.1 and 23 more in the pin evidence |
| 3 | GND | B0.2, B1.2, B2.2, B3.2, B4.2, B5.2, C1.2, C2.2, IC1.6 (VSS), IC2.12 (GND), JOY1.1, JP1.1 and 23 more in the pin evidence |

## JP1 · Joystick axes

XOUT and YOUT reach IC2.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | D1.A, IC1.12 (A1), IC1.13 (A2), IC1.14 (~{RESET}), IC1.5 (VDD), IC2.3 (V+), R1.1, RPI1.1 (3.3V), RPI1.17 (3.3V), SJ1.3 |
| 1 | GND | B0.2, B1.2, B2.2, B3.2, B4.2, B5.2, C1.2, C2.2, IC1.6 (VSS), IC2.12 (GND), JOY1.1, JP2.1 and 25 more in the pin evidence |
| 3 | XOUT | IC2.5 (+IN), IC2.6 (-IN) |
| 2 | YOUT | IC2.10 (-IN), IC2.9 (+IN) |

## JOY1 · Joystick contacts

J1_0–3 and ground reach the direction inputs.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | B0.2, B1.2, B2.2, B3.2, B4.2, B5.2, C1.2, C2.2, IC1.6 (VSS), IC2.12 (GND), JP1.1, JP2.1 and 25 more in the pin evidence |
| 5 | J1_0 | IC1.28 (GPB3) |
| 4 | J1_1 | IC1.27 (GPB2) |
| 3 | J1_2 | IC1.26 (GPB1) |
| 2 | J1_3 | IC1.25 (GPB0) |

## RPI1 · Pi arcade inputs and audio

GPIO lines share the Pi rows with the BCLK, LRCLK and DIN digital audio path.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/host/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C1.1, C2.1, R4.2, SJ2.1, U1.7 (VDD), U1.8 (VDD) |
| 4 | +5V | C1.1, C2.1, R4.2, SJ2.1, U1.7 (VDD), U1.8 (VDD) |
| 1 | 3.3V | D1.A, IC1.12 (A1), IC1.13 (A2), IC1.14 (~{RESET}), IC1.5 (VDD), IC2.3 (V+), JP1.4, R1.1, SJ1.3 |
| 17 | 3.3V | D1.A, IC1.12 (A1), IC1.13 (A2), IC1.14 (~{RESET}), IC1.5 (VDD), IC2.3 (V+), JP1.4, R1.1, SJ1.3 |
| 12 | BCLK | CONN1.7, U1.16 (BCLK) |
| 40 | DIN | CONN1.25, U1.1 (DIN) |
| 28 | EECLK | — |
| 27 | EEDATA | — |
| 14 | GND | B0.2, B1.2, B2.2, B3.2, B4.2, B5.2, C1.2, C2.2, IC1.6 (VSS), IC2.12 (GND), JOY1.1, JP1.1 and 18 more in the pin evidence |
| 20 | GND | B0.2, B1.2, B2.2, B3.2, B4.2, B5.2, C1.2, C2.2, IC1.6 (VSS), IC2.12 (GND), JOY1.1, JP1.1 and 18 more in the pin evidence |
| 25 | GND | B0.2, B1.2, B2.2, B3.2, B4.2, B5.2, C1.2, C2.2, IC1.6 (VSS), IC2.12 (GND), JOY1.1, JP1.1 and 18 more in the pin evidence |
| 30 | GND | B0.2, B1.2, B2.2, B3.2, B4.2, B5.2, C1.2, C2.2, IC1.6 (VSS), IC2.12 (GND), JOY1.1, JP1.1 and 18 more in the pin evidence |
| 34 | GND | B0.2, B1.2, B2.2, B3.2, B4.2, B5.2, C1.2, C2.2, IC1.6 (VSS), IC2.12 (GND), JOY1.1, JP1.1 and 18 more in the pin evidence |
| 39 | GND | B0.2, B1.2, B2.2, B3.2, B4.2, B5.2, C1.2, C2.2, IC1.6 (VSS), IC2.12 (GND), JOY1.1, JP1.1 and 18 more in the pin evidence |
| 6 | GND | B0.2, B1.2, B2.2, B3.2, B4.2, B5.2, C1.2, C2.2, IC1.6 (VSS), IC2.12 (GND), JOY1.1, JP1.1 and 18 more in the pin evidence |
| 9 | GND | B0.2, B1.2, B2.2, B3.2, B4.2, B5.2, C1.2, C2.2, IC1.6 (VSS), IC2.12 (GND), JOY1.1, JP1.1 and 18 more in the pin evidence |
| 7 | GPIO4 | CONN1.5 |
| 29 | GPIO5 | CONN1.18 |
| 31 | GPIO6 | CONN1.19 |
| 32 | GPIO12 | CONN1.20 |
| 33 | GPIO13 | CONN1.21 |
| 36 | GPIO16 | CONN1.22 |
| 11 | GPIO17 | CONN1.6, IC1.16 (INTA), R5.2 |
| 38 | GPIO20 | CONN1.24 |
| 15 | GPIO22 | CONN1.9 |
| 16 | GPIO23 | CONN1.10 |
| 18 | GPIO24 | CONN1.11 |
| 22 | GPIO25 | CONN1.12 |
| 37 | GPIO26 | — |
| 13 | GPIO27 | CONN1.8 |
| 35 | LRCLK | CONN1.23, U1.14 (LRCLK) |
| 10 | RXD | CONN1.4 |
| 5 | SCL | CONN1.2, IC1.8 (SCL) |
| 3 | SDA | CONN1.1, IC1.9 (SDA) |
| 24 | SPI_CE0 | CONN1.16 |
| 26 | SPI_CE1 | CONN1.17 |
| 21 | SPI_MISO | CONN1.14 |
| 19 | SPI_MOSI | CONN1.13 |
| 23 | SPI_SCLK | CONN1.15 |
| 8 | TXD | CONN1.3 |

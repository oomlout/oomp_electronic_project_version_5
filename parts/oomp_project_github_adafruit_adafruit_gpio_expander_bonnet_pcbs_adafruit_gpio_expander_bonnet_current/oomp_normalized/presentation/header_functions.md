# Adafruit GPIO Expander Bonnet · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP9 · I²C access

SCL_3V and SDA_3V reach the low side of Q1/2.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | SCL_3V | CONN1.4 (SCL), Q1.2 (S), R7.1, RPI1.5 (SCL), RPI1.S5 (SCL) |
| 1 | SDA_3V | CONN1.3 (SDA), Q2.2 (S), R6.2, RPI1.3 (SDA), RPI1.S3 (SDA) |

## PIN1 · Pi buses and GPIO

SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GPIO4 | RPI1.7 (GPIO4), RPI1.S7 (GPIO4) |
| 16 | GPIO5 | RPI1.29 (GPIO5), RPI1.S29 (GPIO5) |
| 17 | GPIO6 | RPI1.31 (GPIO6), RPI1.S31 (GPIO6) |
| 18 | GPIO12 | RPI1.32 (GPIO12), RPI1.S32 (GPIO12) |
| 19 | GPIO13 | RPI1.33 (GPIO13), RPI1.S33 (GPIO13) |
| 20 | GPIO16 | RPI1.36 (GPIO16), RPI1.S36 (GPIO16) |
| 4 | GPIO17 | RPI1.11 (GPIO17), RPI1.S11 (GPIO17) |
| 5 | GPIO18 | RPI1.12 (GPIO18), RPI1.S12 (GPIO18) |
| 21 | GPIO19 | RPI1.35 (GPIO19), RPI1.S35 (GPIO19) |
| 7 | GPIO22 | RPI1.15 (GPIO22), RPI1.S15 (GPIO22) |
| 8 | GPIO23 | RPI1.16 (GPIO23), RPI1.S16 (GPIO23) |
| 9 | GPIO24 | RPI1.18 (GPIO24), RPI1.S18 (GPIO24) |
| 10 | GPIO25 | RPI1.22 (GPIO25), RPI1.S22 (GPIO25) |
| 6 | GPIO27 | RPI1.13 (GPIO27), RPI1.S13 (GPIO27) |
| 2 | RXD | RPI1.10 (RXD), RPI1.S10 (RXD) |
| 14 | SPI_CE0 | RPI1.24 (#SPI_CE0), RPI1.S24 (#SPI_CE0) |
| 15 | SPI_CE1 | RPI1.26 (#SPI_CE1), RPI1.S26 (#SPI_CE1) |
| 12 | SPI_MISO | RPI1.21 (SPI_MISO), RPI1.S21 (SPI_MISO) |
| 11 | SPI_MOSI | RPI1.19 (SPI_MOSI), RPI1.S19 (SPI_MOSI) |
| 13 | SPI_SCLK | RPI1.23 (SPI_SCLK), RPI1.S23 (SPI_SCLK) |
| 1 | TXD | RPI1.8 (TXD), RPI1.S8 (TXD) |

## JP1 · Ground access

Shared contacts on GND.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP2.10, JP2.12, JP2.14, JP2.16, JP2.2 and 31 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP2.10, JP2.12, JP2.14, JP2.16, JP2.2 and 31 more in the pin evidence |

## JP3 · Power rails

Shared contacts on 3.3V.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, CONN1.2 (V+), Q1.1 (G), Q2.1 (G), R6.1, R7.2, R8.2, R9.2, U1.5 (OUT), VIO_SELECT0.3 |
| 2 | 3.3V | C1.1, CONN1.2 (V+), Q1.1 (G), Q2.1 (G), R6.1, R7.2, R8.2, R9.2, U1.5 (OUT), VIO_SELECT0.3 |

## JP5 · Digital I/O

GPIO20 and GPIO21 reach the Pi.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO20 | RPI1.38 (GPIO20), RPI1.S38 (GPIO20) |
| 2 | GPIO21 | RPI1.40 (GPIO21), RPI1.S40 (GPIO21) |

## JP6 · Power rails

Shared contacts on 5.0V.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5.0V | C3.1, RPI1.2 (5.0V), RPI1.4 (5.0V), RPI1.S2 (5.0V), RPI1.S4 (5.0V), U1.1 (IN), U1.3 (EN), VIO_SELECT0.1 |
| 2 | 5.0V | C3.1, RPI1.2 (5.0V), RPI1.4 (5.0V), RPI1.S2 (5.0V), RPI1.S4 (5.0V), U1.1 (IN), U1.3 (EN), VIO_SELECT0.1 |

## JP8 · Control contacts

INTA and INTB reach IC1 with separate pull-ups.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | INTA | IC1.20 (INTA), R8.1 |
| 1 | INTB | IC1.19 (INTB), R9.1 |

## JP2 · Digital I/O

GPA0 through GPA7 reach IC1.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP7.10, JP7.12, JP7.14 and 25 more in the pin evidence |
| 12 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP7.10, JP7.12, JP7.14 and 25 more in the pin evidence |
| 14 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP7.10, JP7.12, JP7.14 and 25 more in the pin evidence |
| 16 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP7.10, JP7.12, JP7.14 and 25 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP7.10, JP7.12, JP7.14 and 25 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP7.10, JP7.12, JP7.14 and 25 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP7.10, JP7.12, JP7.14 and 25 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP7.10, JP7.12, JP7.14 and 25 more in the pin evidence |
| 1 | GPA0 | IC1.21 (GPA0) |
| 3 | GPA1 | IC1.22 (GPA1) |
| 5 | GPA2 | IC1.23 (GPA2) |
| 7 | GPA3 | IC1.24 (GPA3) |
| 9 | GPA4 | IC1.25 (GPA4) |
| 11 | GPA5 | IC1.26 (GPA5) |
| 13 | GPA6 | IC1.27 (GPA6) |
| 15 | GPA7 | IC1.28 (GPA7) |

## JP7 · Digital I/O

GPB0 through GPB7 reach IC1. Pin 1 follows original GPB0.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 25 more in the pin evidence |
| 12 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 25 more in the pin evidence |
| 14 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 25 more in the pin evidence |
| 16 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 25 more in the pin evidence |
| 2 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 25 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 25 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 25 more in the pin evidence |
| 8 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 25 more in the pin evidence |
| 1 | GPB0 | IC1.1 (GPB0) |
| 3 | GPB1 | IC1.2 (GPB1) |
| 5 | GPB2 | IC1.3 (GPB2) |
| 7 | GPB3 | IC1.4 (GPB3) |
| 9 | GPB4 | IC1.5 (GPB4) |
| 11 | GPB5 | IC1.6 (GPB5) |
| 13 | GPB6 | IC1.7 (GPB6) |
| 15 | GPB7 | IC1.8 (GPB7) |

## RPI1 · Pi expander bus

SCL_3V and SDA_3V serve the expander. The 3.3VPI label has no other endpoint.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/host/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3VPI | — |
| 17 | 3.3VPI | — |
| S1 | 3.3VPI | — |
| S17 | 3.3VPI | — |
| 2 | 5.0V | C3.1, JP6.1, JP6.2, U1.1 (IN), U1.3 (EN), VIO_SELECT0.1 |
| 4 | 5.0V | C3.1, JP6.1, JP6.2, U1.1 (IN), U1.3 (EN), VIO_SELECT0.1 |
| S2 | 5.0V | C3.1, JP6.1, JP6.2, U1.1 (IN), U1.3 (EN), VIO_SELECT0.1 |
| S4 | 5.0V | C3.1, JP6.1, JP6.2, U1.1 (IN), U1.3 (EN), VIO_SELECT0.1 |
| 28 | EECLK | — |
| S28 | EECLK | — |
| 27 | EEDATA | — |
| S27 | EEDATA | — |
| 14 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 17 more in the pin evidence |
| 20 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 17 more in the pin evidence |
| 25 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 17 more in the pin evidence |
| 30 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 17 more in the pin evidence |
| 34 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 17 more in the pin evidence |
| 39 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 17 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 17 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 17 more in the pin evidence |
| S14 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 17 more in the pin evidence |
| S20 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 17 more in the pin evidence |
| S25 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 17 more in the pin evidence |
| S30 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 17 more in the pin evidence |
| S34 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 17 more in the pin evidence |
| S39 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 17 more in the pin evidence |
| S6 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 17 more in the pin evidence |
| S9 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), IC1.10 (VSS), JP1.1, JP1.2, JP2.10, JP2.12, JP2.14 and 17 more in the pin evidence |
| 7 | GPIO4 | PIN1.3 |
| S7 | GPIO4 | PIN1.3 |
| 29 | GPIO5 | PIN1.16 |
| S29 | GPIO5 | PIN1.16 |
| 31 | GPIO6 | PIN1.17 |
| S31 | GPIO6 | PIN1.17 |
| 32 | GPIO12 | PIN1.18 |
| S32 | GPIO12 | PIN1.18 |
| 33 | GPIO13 | PIN1.19 |
| S33 | GPIO13 | PIN1.19 |
| 36 | GPIO16 | PIN1.20 |
| S36 | GPIO16 | PIN1.20 |
| 11 | GPIO17 | PIN1.4 |
| S11 | GPIO17 | PIN1.4 |
| 12 | GPIO18 | PIN1.5 |
| S12 | GPIO18 | PIN1.5 |
| 35 | GPIO19 | PIN1.21 |
| S35 | GPIO19 | PIN1.21 |
| 38 | GPIO20 | JP5.1 |
| S38 | GPIO20 | JP5.1 |
| 40 | GPIO21 | JP5.2 |
| S40 | GPIO21 | JP5.2 |
| 15 | GPIO22 | PIN1.7 |
| S15 | GPIO22 | PIN1.7 |
| 16 | GPIO23 | PIN1.8 |
| S16 | GPIO23 | PIN1.8 |
| 18 | GPIO24 | PIN1.9 |
| S18 | GPIO24 | PIN1.9 |
| 22 | GPIO25 | PIN1.10 |
| S22 | GPIO25 | PIN1.10 |
| 37 | GPIO26 | — |
| S37 | GPIO26 | — |
| 13 | GPIO27 | PIN1.6 |
| S13 | GPIO27 | PIN1.6 |
| 10 | RXD | PIN1.2 |
| S10 | RXD | PIN1.2 |
| 5 | SCL_3V | CONN1.4 (SCL), JP9.2, Q1.2 (S), R7.1 |
| S5 | SCL_3V | CONN1.4 (SCL), JP9.2, Q1.2 (S), R7.1 |
| 3 | SDA_3V | CONN1.3 (SDA), JP9.1, Q2.2 (S), R6.2 |
| S3 | SDA_3V | CONN1.3 (SDA), JP9.1, Q2.2 (S), R6.2 |
| 24 | SPI_CE0 | PIN1.14 |
| S24 | SPI_CE0 | PIN1.14 |
| 26 | SPI_CE1 | PIN1.15 |
| S26 | SPI_CE1 | PIN1.15 |
| 21 | SPI_MISO | PIN1.12 |
| S21 | SPI_MISO | PIN1.12 |
| 19 | SPI_MOSI | PIN1.11 |
| S19 | SPI_MOSI | PIN1.11 |
| 23 | SPI_SCLK | PIN1.13 |
| S23 | SPI_SCLK | PIN1.13 |
| 8 | TXD | PIN1.1 |
| S8 | TXD | PIN1.1 |

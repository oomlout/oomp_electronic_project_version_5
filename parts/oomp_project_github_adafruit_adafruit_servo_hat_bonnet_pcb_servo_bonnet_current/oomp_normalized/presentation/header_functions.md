# Servo Bonnet · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## CONN1 · Pi signal access

Connect to RPI1 SCL/SDA, RXD/TXD, MOSI, MISO, SCLK, both chip selects and 16 GPIO. SCL/SDA also drive U2.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GPIO4 | RPI1.7 (GPIO4), RPI1.S7 (GPIO4) |
| 18 | GPIO5 | RPI1.29 (GPIO5), RPI1.S29 (GPIO5) |
| 19 | GPIO6 | RPI1.31 (GPIO6), RPI1.S31 (GPIO6) |
| 20 | GPIO12 | RPI1.32 (GPIO12), RPI1.S32 (GPIO12) |
| 21 | GPIO13 | RPI1.33 (GPIO13), RPI1.S33 (GPIO13) |
| 22 | GPIO16 | RPI1.36 (GPIO16), RPI1.S36 (GPIO16) |
| 6 | GPIO17 | RPI1.11 (GPIO17), RPI1.S11 (GPIO17) |
| 7 | GPIO18 | RPI1.12 (GPIO18), RPI1.S12 (GPIO18) |
| 23 | GPIO19 | RPI1.35 (GPIO19), RPI1.S35 (GPIO19) |
| 24 | GPIO20 | RPI1.38 (GPIO20), RPI1.S38 (GPIO20) |
| 25 | GPIO21 | RPI1.40 (GPIO21), RPI1.S40 (GPIO21) |
| 9 | GPIO22 | RPI1.15 (GPIO22), RPI1.S15 (GPIO22) |
| 10 | GPIO23 | RPI1.16 (GPIO23), RPI1.S16 (GPIO23) |
| 11 | GPIO24 | RPI1.18 (GPIO24), RPI1.S18 (GPIO24) |
| 12 | GPIO25 | RPI1.22 (GPIO25), RPI1.S22 (GPIO25) |
| 8 | GPIO27 | RPI1.13 (GPIO27), RPI1.S13 (GPIO27) |
| 4 | RXD | RPI1.10 (RXD), RPI1.S10 (RXD) |
| 2 | SCL | RPI1.5 (SCL), RPI1.S5 (SCL), U2.26 (SCL) |
| 1 | SDA | RPI1.3 (SDA), RPI1.S3 (SDA), U2.27 (SDA) |
| 16 | SPI_CE0 | RPI1.24 (#SPI_CE0), RPI1.S24 (#SPI_CE0) |
| 17 | SPI_CE1 | RPI1.26 (#SPI_CE1), RPI1.S26 (#SPI_CE1) |
| 14 | SPI_MISO | RPI1.21 (SPI_MISO), RPI1.S21 (SPI_MISO) |
| 13 | SPI_MOSI | RPI1.19 (SPI_MOSI), RPI1.S19 (SPI_MOSI) |
| 15 | SPI_SCLK | RPI1.23 (SPI_SCLK), RPI1.S23 (SPI_SCLK) |
| 3 | TXD | RPI1.8 (TXD), RPI1.S8 (TXD) |

## JP4 · Pi rails

Connect to RPI1 3.3V, 5.0V and ground. Servo +5V uses a separate path.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | RPI1.1 (3.3V), RPI1.17 (3.3V), RPI1.S1 (3.3V), RPI1.S17 (3.3V), IO_LEVEL0.1 |
| 1 | 5.0V | RPI1.2 (5.0V), RPI1.4 (5.0V), RPI1.S2 (5.0V), RPI1.S4 (5.0V), IO_LEVEL0.3 |
| 3 | GND | RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND), RPI1.9 (GND), RPI1.S14 (GND), RPI1.S20 (GND), RPI1.S25 (GND), RPI1.S30 (GND) and 36 more in the pin evidence |

## JP1 · Servo PWM 4-7

U2 PWM4 to PWM7 via R11 with +5V and ground for each servo.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | +5V | C2.+, JP2.11, JP2.2, JP2.5, JP2.8, JP5.11, JP5.2, JP5.5, JP5.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 2 | +5V | C2.+, JP2.11, JP2.2, JP2.5, JP2.8, JP5.11, JP5.2, JP5.5, JP5.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 5 | +5V | C2.+, JP2.11, JP2.2, JP2.5, JP2.8, JP5.11, JP5.2, JP5.5, JP5.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 8 | +5V | C2.+, JP2.11, JP2.2, JP2.5, JP2.8, JP5.11, JP5.2, JP5.5, JP5.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 12 | GND | RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND), RPI1.9 (GND), RPI1.S14 (GND), RPI1.S20 (GND), RPI1.S25 (GND), RPI1.S30 (GND) and 33 more in the pin evidence |
| 3 | GND | RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND), RPI1.9 (GND), RPI1.S14 (GND), RPI1.S20 (GND), RPI1.S25 (GND), RPI1.S30 (GND) and 33 more in the pin evidence |
| 6 | GND | RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND), RPI1.9 (GND), RPI1.S14 (GND), RPI1.S20 (GND), RPI1.S25 (GND), RPI1.S30 (GND) and 33 more in the pin evidence |
| 9 | GND | RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND), RPI1.9 (GND), RPI1.S14 (GND), RPI1.S20 (GND), RPI1.S25 (GND), RPI1.S30 (GND) and 33 more in the pin evidence |
| 1 | Net-(R11A-2) | R11.8 (2) |
| 4 | Net-(R11B-2) | R11.7 (2) |
| 7 | Net-(R11C-2) | R11.6 (2) |
| 10 | Net-(R11D-2) | R11.5 (2) |

## JP2 · Servo PWM 0-3

U2 PWM0 to PWM3 via R13 with +5V and ground for each servo.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | +5V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP5.11, JP5.2, JP5.5, JP5.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 2 | +5V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP5.11, JP5.2, JP5.5, JP5.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 5 | +5V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP5.11, JP5.2, JP5.5, JP5.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 8 | +5V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP5.11, JP5.2, JP5.5, JP5.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 12 | GND | RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND), RPI1.9 (GND), RPI1.S14 (GND), RPI1.S20 (GND), RPI1.S25 (GND), RPI1.S30 (GND) and 33 more in the pin evidence |
| 3 | GND | RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND), RPI1.9 (GND), RPI1.S14 (GND), RPI1.S20 (GND), RPI1.S25 (GND), RPI1.S30 (GND) and 33 more in the pin evidence |
| 6 | GND | RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND), RPI1.9 (GND), RPI1.S14 (GND), RPI1.S20 (GND), RPI1.S25 (GND), RPI1.S30 (GND) and 33 more in the pin evidence |
| 9 | GND | RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND), RPI1.9 (GND), RPI1.S14 (GND), RPI1.S20 (GND), RPI1.S25 (GND), RPI1.S30 (GND) and 33 more in the pin evidence |
| 1 | Net-(R13A-2) | R13.8 (2) |
| 4 | Net-(R13B-2) | R13.7 (2) |
| 7 | Net-(R13C-2) | R13.6 (2) |
| 10 | Net-(R13D-2) | R13.5 (2) |

## JP5 · Servo PWM 12-15

U2 PWM12 to PWM15 via R12 with +5V and ground for each servo.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | +5V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP2.11, JP2.2, JP2.5, JP2.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 2 | +5V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP2.11, JP2.2, JP2.5, JP2.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 5 | +5V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP2.11, JP2.2, JP2.5, JP2.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 8 | +5V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP2.11, JP2.2, JP2.5, JP2.8, JP6.11, JP6.2, JP6.5 and 3 more in the pin evidence |
| 12 | GND | RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND), RPI1.9 (GND), RPI1.S14 (GND), RPI1.S20 (GND), RPI1.S25 (GND), RPI1.S30 (GND) and 33 more in the pin evidence |
| 3 | GND | RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND), RPI1.9 (GND), RPI1.S14 (GND), RPI1.S20 (GND), RPI1.S25 (GND), RPI1.S30 (GND) and 33 more in the pin evidence |
| 6 | GND | RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND), RPI1.9 (GND), RPI1.S14 (GND), RPI1.S20 (GND), RPI1.S25 (GND), RPI1.S30 (GND) and 33 more in the pin evidence |
| 9 | GND | RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND), RPI1.9 (GND), RPI1.S14 (GND), RPI1.S20 (GND), RPI1.S25 (GND), RPI1.S30 (GND) and 33 more in the pin evidence |
| 1 | Net-(R12A-2) | R12.8 (2) |
| 4 | Net-(R12B-2) | R12.7 (2) |
| 7 | Net-(R12C-2) | R12.6 (2) |
| 10 | Net-(R12D-2) | R12.5 (2) |

## JP6 · Servo PWM 8-11

U2 PWM8 to PWM11 via R14 with +5V and ground for each servo.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | +5V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP2.11, JP2.2, JP2.5, JP2.8, JP5.11, JP5.2, JP5.5 and 3 more in the pin evidence |
| 2 | +5V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP2.11, JP2.2, JP2.5, JP2.8, JP5.11, JP5.2, JP5.5 and 3 more in the pin evidence |
| 5 | +5V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP2.11, JP2.2, JP2.5, JP2.8, JP5.11, JP5.2, JP5.5 and 3 more in the pin evidence |
| 8 | +5V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, JP2.11, JP2.2, JP2.5, JP2.8, JP5.11, JP5.2, JP5.5 and 3 more in the pin evidence |
| 12 | GND | RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND), RPI1.9 (GND), RPI1.S14 (GND), RPI1.S20 (GND), RPI1.S25 (GND), RPI1.S30 (GND) and 33 more in the pin evidence |
| 3 | GND | RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND), RPI1.9 (GND), RPI1.S14 (GND), RPI1.S20 (GND), RPI1.S25 (GND), RPI1.S30 (GND) and 33 more in the pin evidence |
| 6 | GND | RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND), RPI1.9 (GND), RPI1.S14 (GND), RPI1.S20 (GND), RPI1.S25 (GND), RPI1.S30 (GND) and 33 more in the pin evidence |
| 9 | GND | RPI1.14 (GND), RPI1.20 (GND), RPI1.25 (GND), RPI1.30 (GND), RPI1.34 (GND), RPI1.39 (GND), RPI1.6 (GND), RPI1.9 (GND), RPI1.S14 (GND), RPI1.S20 (GND), RPI1.S25 (GND), RPI1.S30 (GND) and 33 more in the pin evidence |
| 1 | Net-(R14A-2) | R14.8 (2) |
| 4 | Net-(R14B-2) | R14.7 (2) |
| 7 | Net-(R14C-2) | R14.6 (2) |
| 10 | Net-(R14D-2) | R14.5 (2) |

## RPI1 · Raspberry Pi host

Paired surface and through-hole lands repeat 40 contacts. SCL/SDA drive U2. SPI, UART and GPIO pass to CONN1 with host power on RPI1.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/host/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | IO_LEVEL0.1, JP4.2 |
| 17 | 3.3V | IO_LEVEL0.1, JP4.2 |
| S1 | 3.3V | IO_LEVEL0.1, JP4.2 |
| S17 | 3.3V | IO_LEVEL0.1, JP4.2 |
| 2 | 5.0V | IO_LEVEL0.3, JP4.1 |
| 4 | 5.0V | IO_LEVEL0.3, JP4.1 |
| S2 | 5.0V | IO_LEVEL0.3, JP4.1 |
| S4 | 5.0V | IO_LEVEL0.3, JP4.1 |
| 28 | EECLK | — |
| S28 | EECLK | — |
| 27 | EEDATA | — |
| S27 | EEDATA | — |
| 14 | GND | C1.2, C2.-, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP4.3, JP5.12 and 21 more in the pin evidence |
| 20 | GND | C1.2, C2.-, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP4.3, JP5.12 and 21 more in the pin evidence |
| 25 | GND | C1.2, C2.-, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP4.3, JP5.12 and 21 more in the pin evidence |
| 30 | GND | C1.2, C2.-, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP4.3, JP5.12 and 21 more in the pin evidence |
| 34 | GND | C1.2, C2.-, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP4.3, JP5.12 and 21 more in the pin evidence |
| 39 | GND | C1.2, C2.-, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP4.3, JP5.12 and 21 more in the pin evidence |
| 6 | GND | C1.2, C2.-, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP4.3, JP5.12 and 21 more in the pin evidence |
| 9 | GND | C1.2, C2.-, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP4.3, JP5.12 and 21 more in the pin evidence |
| S14 | GND | C1.2, C2.-, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP4.3, JP5.12 and 21 more in the pin evidence |
| S20 | GND | C1.2, C2.-, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP4.3, JP5.12 and 21 more in the pin evidence |
| S25 | GND | C1.2, C2.-, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP4.3, JP5.12 and 21 more in the pin evidence |
| S30 | GND | C1.2, C2.-, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP4.3, JP5.12 and 21 more in the pin evidence |
| S34 | GND | C1.2, C2.-, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP4.3, JP5.12 and 21 more in the pin evidence |
| S39 | GND | C1.2, C2.-, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP4.3, JP5.12 and 21 more in the pin evidence |
| S6 | GND | C1.2, C2.-, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP4.3, JP5.12 and 21 more in the pin evidence |
| S9 | GND | C1.2, C2.-, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP4.3, JP5.12 and 21 more in the pin evidence |
| 7 | GPIO4 | CONN1.5 |
| S7 | GPIO4 | CONN1.5 |
| 29 | GPIO5 | CONN1.18 |
| S29 | GPIO5 | CONN1.18 |
| 31 | GPIO6 | CONN1.19 |
| S31 | GPIO6 | CONN1.19 |
| 32 | GPIO12 | CONN1.20 |
| S32 | GPIO12 | CONN1.20 |
| 33 | GPIO13 | CONN1.21 |
| S33 | GPIO13 | CONN1.21 |
| 36 | GPIO16 | CONN1.22 |
| S36 | GPIO16 | CONN1.22 |
| 11 | GPIO17 | CONN1.6 |
| S11 | GPIO17 | CONN1.6 |
| 12 | GPIO18 | CONN1.7 |
| S12 | GPIO18 | CONN1.7 |
| 35 | GPIO19 | CONN1.23 |
| S35 | GPIO19 | CONN1.23 |
| 38 | GPIO20 | CONN1.24 |
| S38 | GPIO20 | CONN1.24 |
| 40 | GPIO21 | CONN1.25 |
| S40 | GPIO21 | CONN1.25 |
| 15 | GPIO22 | CONN1.9 |
| S15 | GPIO22 | CONN1.9 |
| 16 | GPIO23 | CONN1.10 |
| S16 | GPIO23 | CONN1.10 |
| 18 | GPIO24 | CONN1.11 |
| S18 | GPIO24 | CONN1.11 |
| 22 | GPIO25 | CONN1.12 |
| S22 | GPIO25 | CONN1.12 |
| 37 | GPIO26 | — |
| S37 | GPIO26 | — |
| 13 | GPIO27 | CONN1.8 |
| S13 | GPIO27 | CONN1.8 |
| 10 | RXD | CONN1.4 |
| S10 | RXD | CONN1.4 |
| 5 | SCL | CONN1.2, U2.26 (SCL) |
| S5 | SCL | CONN1.2, U2.26 (SCL) |
| 3 | SDA | CONN1.1, U2.27 (SDA) |
| S3 | SDA | CONN1.1, U2.27 (SDA) |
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

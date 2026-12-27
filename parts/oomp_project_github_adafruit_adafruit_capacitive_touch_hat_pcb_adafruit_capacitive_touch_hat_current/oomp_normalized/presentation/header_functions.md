# Adafruit Capacitive Touch HAT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## ADDR0 · Control contacts

ADDR reaches U2 and R6.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ADDR | R6.2, U2.4 (ADDR) |

## IRQ0 · Control contacts

IRQ reaches U2 and the indicator branch.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | IRQ | D1.C, SJ2.1, U2.1 (#IRQ) |

## JP1 · Touch electrode

ELEC11 reaches U2 and the matching clip.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC11 | AL12.P$1 (1), AL12.P$2 (1), U2.19 (ELE11/LED7) |

## JP10 · Touch electrode

ELEC2 reaches U2 and the matching clip.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC2 | AL3.P$1 (1), AL3.P$2 (1), U2.10 (ELE2) |

## JP11 · Touch electrode

ELEC1 reaches U2 and the matching clip.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC1 | AL2.P$1 (1), AL2.P$2 (1), U2.9 (ELE1) |

## JP12 · Touch electrode

ELEC0 reaches U2 and the matching clip.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC0 | AL1.P$1 (1), AL1.P$2 (1), U2.8 (ELE0) |

## JP2 · Touch electrode

ELEC10 reaches U2 and the matching clip.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC10 | AL11.P$1 (1), AL11.P$2 (1), U2.18 (ELE10/LED6) |

## JP3 · Touch electrode

ELEC9 reaches U2 and the matching clip.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC9 | AL10.P$1 (1), AL10.P$2 (1), U2.17 (ELE9/LED5) |

## JP4 · Touch electrode

ELEC8 reaches U2 and the matching clip.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC8 | AL9.P$1 (1), AL9.P$2 (1), U2.16 (ELE8/LED4) |

## JP5 · Touch electrode

ELEC7 reaches U2 and the matching clip.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC7 | AL8.P$1 (1), AL8.P$2 (1), U2.15 (ELE7/LED3) |

## JP6 · Touch electrode

ELEC6 reaches U2 and the matching clip.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC6 | AL7.P$1 (1), AL7.P$2 (1), U2.14 (ELE6/LED2) |

## JP7 · Touch electrode

ELEC5 reaches U2 and the matching clip.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC5 | AL6.P$1 (1), AL6.P$2 (1), U2.13 (ELE5/LED1) |

## JP8 · Touch electrode

ELEC4 reaches U2 and the matching clip.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC4 | AL5.P$1 (1), AL5.P$2 (1), U2.12 (ELE4/LED0) |

## JP9 · Touch electrode

ELEC3 reaches U2 and the matching clip.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ELEC3 | AL4.P$1 (1), AL4.P$2 (1), U2.11 (ELE3) |

## UNK#26 · Digital I/O

GPIO26 reaches the selectable IRQ path through SJ2.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO26 | RPI1.37 (GPIO26), SJ2.2 |

## CONN1 · Pi buses and GPIO

SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GPIO4 | RPI1.7 (GPIO4) |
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
| 4 | RXD | RPI1.10 (RXD) |
| 2 | SCL | RPI1.5 (SCL), U2.2 (SCL) |
| 1 | SDA | RPI1.3 (SDA), U2.3 (SDA) |
| 16 | SPI_CE0 | RPI1.24 (#SPI_CE0) |
| 17 | SPI_CE1 | RPI1.26 (#SPI_CE1) |
| 14 | SPI_MISO | RPI1.21 (SPI_MISO) |
| 13 | SPI_MOSI | RPI1.19 (SPI_MOSI) |
| 15 | SPI_SCLK | RPI1.23 (SPI_SCLK) |
| 3 | TXD | RPI1.8 (TXD) |

## RPI1 · Pi touch controller

SCL and SDA serve the touch interface alongside GPIO, supply rails and ground.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/host/raspberry_pi`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C3.1, R1.2, R2.2, R3.2, R7.2, U1.8 (VCC), U2.20 (VDD) |
| 17 | 3.3V | C1.1, C3.1, R1.2, R2.2, R3.2, R7.2, U1.8 (VCC), U2.20 (VDD) |
| 2 | 5.0V | — |
| 4 | 5.0V | — |
| 28 | EECLK | R2.1, U1.6 (SCL) |
| 27 | EEDATA | R1.1, U1.5 (SDA) |
| 14 | GND | C1.2, C3.2, C4.2, R5.1, R6.1, SJ1.1, U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U2.6 (VSS) |
| 20 | GND | C1.2, C3.2, C4.2, R5.1, R6.1, SJ1.1, U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U2.6 (VSS) |
| 25 | GND | C1.2, C3.2, C4.2, R5.1, R6.1, SJ1.1, U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U2.6 (VSS) |
| 30 | GND | C1.2, C3.2, C4.2, R5.1, R6.1, SJ1.1, U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U2.6 (VSS) |
| 34 | GND | C1.2, C3.2, C4.2, R5.1, R6.1, SJ1.1, U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U2.6 (VSS) |
| 39 | GND | C1.2, C3.2, C4.2, R5.1, R6.1, SJ1.1, U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U2.6 (VSS) |
| 6 | GND | C1.2, C3.2, C4.2, R5.1, R6.1, SJ1.1, U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U2.6 (VSS) |
| 9 | GND | C1.2, C3.2, C4.2, R5.1, R6.1, SJ1.1, U1.1 (A0), U1.2 (A1), U1.3 (A2), U1.4 (GND), U2.6 (VSS) |
| 7 | GPIO4 | CONN1.5 |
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
| 37 | GPIO26 | SJ2.2, UNK#26.1 |
| 13 | GPIO27 | CONN1.8 |
| 10 | RXD | CONN1.4 |
| 5 | SCL | CONN1.2, U2.2 (SCL) |
| 3 | SDA | CONN1.1, U2.3 (SDA) |
| 24 | SPI_CE0 | CONN1.16 |
| 26 | SPI_CE1 | CONN1.17 |
| 21 | SPI_MISO | CONN1.14 |
| 19 | SPI_MOSI | CONN1.13 |
| 23 | SPI_SCLK | CONN1.15 |
| 8 | TXD | CONN1.3 |

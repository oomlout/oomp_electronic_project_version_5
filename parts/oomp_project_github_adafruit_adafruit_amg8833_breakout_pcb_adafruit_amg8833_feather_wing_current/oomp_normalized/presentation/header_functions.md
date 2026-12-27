# Adafruit AMG8833 Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · Feather bus

SCL, SDA and GPIO contacts share MS1 alongside EN and USB.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | EN | MS1.27 (EN) |
| 10 | H | MS1.19 (GPIO5) |
| 9 | I | MS1.20 (GPIO6) |
| 8 | J | MS1.21 (GPIO9) |
| 7 | K | MS1.22 (GPIO10) |
| 6 | L | MS1.23 (GPIO11) |
| 5 | M | MS1.24 (GPIO12) |
| 4 | N | MS1.25 (GPIO13) |
| 11 | SCL | MS1.18 (GPIOSCL), R4.1, U1.3 (SCL) |
| 12 | SDA | MS1.17 (GPIOSDA), R2.1, U1.2 (SDA) |
| 3 | USB | MS1.26 (USB) |
| 1 | VBAT | MS1.28 (VBAT) |

## JP3 · Feather I/O

SPI, RX, TX and analog contacts pass directly to MS1 along with reset and power.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | A | MS1.5 (GPIOA0) |
| 14 | AREF | MS1.3 (AREF) |
| 11 | B | MS1.6 (GPIOA1) |
| 10 | C | MS1.7 (GPIOA2) |
| 9 | D | MS1.8 (GPIOA3) |
| 8 | E | MS1.9 (GPIOA4) |
| 7 | F | MS1.10 (GPIOA5) |
| 1 | G | MS1.16 (NC) |
| 13 | GND | C1.2, C4.2, C6.2, MS1.4 (GND), R1.1, SJ1.1, SW1.A (P), SW1.A' (P1), U1.6 (GND) |
| 4 | MISO | MS1.13 (GPIOMISO) |
| 5 | MOSI | MS1.12 (GPIOMOSI) |
| 16 | RESET | MS1.1 (~{RESET}), SW1.B (S), SW1.B' (S1) |
| 3 | RX | MS1.14 (GPIORX) |
| 6 | SCK | MS1.11 (GPIOSCK) |
| 2 | TX | MS1.15 (GPIOTX) |
| 15 | VCC | C1.1, C6.1, MS1.2 (3V), R2.2, R3.2, R4.2, R5.2, U1.13 (VPP), U1.9 (VDD) |

## JP1 · Thermal alert

INT reaches U1 and its pull-up R3.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | INT | R3.1, U1.4 (INT) |

## MS1 · Feather host

SCL and SDA reach AMG8833. SPI and UART pass through JP3.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | A | JP3.12 |
| 3 | AREF | JP3.14 |
| 6 | B | JP3.11 |
| 7 | C | JP3.10 |
| 8 | D | JP3.9 |
| 9 | E | JP3.8 |
| 27 | EN | JP4.2 |
| 10 | F | JP3.7 |
| 16 | G | JP3.1 |
| 4 | GND | C1.2, C4.2, C6.2, JP3.13, R1.1, SJ1.1, SW1.A (P), SW1.A' (P1), U1.6 (GND) |
| 19 | H | JP4.10 |
| 20 | I | JP4.9 |
| 21 | J | JP4.8 |
| 22 | K | JP4.7 |
| 23 | L | JP4.6 |
| 24 | M | JP4.5 |
| 13 | MISO | JP3.4 |
| 12 | MOSI | JP3.5 |
| 25 | N | JP4.4 |
| 1 | RESET | JP3.16, SW1.B (S), SW1.B' (S1) |
| 14 | RX | JP3.3 |
| 11 | SCK | JP3.6 |
| 18 | SCL | JP4.11, R4.1, U1.3 (SCL) |
| 17 | SDA | JP4.12, R2.1, U1.2 (SDA) |
| 15 | TX | JP3.2 |
| 26 | USB | JP4.3 |
| 28 | VBAT | JP4.1 |
| 2 | VCC | C1.1, C6.1, JP3.15, R2.2, R3.2, R4.2, R5.2, U1.13 (VPP), U1.9 (VDD) |

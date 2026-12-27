# Adafruit USB Host Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Feather host

Route SCK, MOSI, MISO, IRQ, CS and reset to U1. VBAT/VBUS feed VIN via diodes. RX/TX, SDA/SCL and GPIO continue to JP1/2.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, C3.1, C18.1, R2.1, U1.2 (VL), U1.23 (VCC) |
| 5 | A | JP2.12 |
| 3 | AREF | — |
| 6 | B | JP2.11 |
| 7 | C | JP2.10 |
| 22 | CS | JP1.7, JP4.2, U1.14 (#SS) |
| 8 | D | JP2.9 |
| 9 | E | JP2.8 |
| 27 | EN | JP1.2 |
| 10 | F | JP2.7 |
| 16 | G | JP2.1 |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C17.2, C18.2, C19.1, C20.1, C24.2 and 9 more in the pin evidence |
| 19 | H | JP1.10 |
| 20 | I | JP1.9 |
| 21 | IRQ | JP1.8, JP4.3, R2.2, U1.18 (INT) |
| 23 | L | JP1.6 |
| 24 | M | JP1.5 |
| 13 | MISO | JP2.4, U1.15 (MISO) |
| 12 | MOSI | JP2.5, U1.16 (MOSI) |
| 25 | N | JP1.4 |
| 1 | RESET | SW1.A (P), SW1.A' (P1), U1.12 (#RES) |
| 14 | RX | JP2.3 |
| 11 | SCK | JP2.6, U1.13 (SCK) |
| 18 | SCL | JP1.11 |
| 17 | SDA | JP1.12 |
| 15 | TX | JP2.2 |
| 28 | VBAT | D2.A, JP1.1 |
| 26 | VBUS | D1.A, JP1.3 |

## JP1 · Feather control row

Reach host SDA/SCL, EN, VBAT, VBUS and GPIO including CS and IRQ to U1.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | CS | JP4.2, MS1.22 (GPIO10), U1.14 (#SS) |
| 2 | EN | MS1.27 (EN) |
| 10 | H | MS1.19 (GPIO5) |
| 9 | I | MS1.20 (GPIO6) |
| 8 | IRQ | JP4.3, MS1.21 (GPIO9), R2.2, U1.18 (INT) |
| 6 | L | MS1.23 (GPIO11) |
| 5 | M | MS1.24 (GPIO12) |
| 4 | N | MS1.25 (GPIO13) |
| 11 | SCL | MS1.18 (GPIOSCL) |
| 12 | SDA | MS1.17 (GPIOSDA) |
| 1 | VBAT | D2.A, MS1.28 (VBAT) |
| 3 | VBUS | D1.A, MS1.26 (USB) |

## JP2 · Feather data row

Host SCK, MOSI and MISO reach U1. RX, TX and A-F pass to MS1. G maps to its NC contact.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | A | MS1.5 (GPIOA0) |
| 11 | B | MS1.6 (GPIOA1) |
| 10 | C | MS1.7 (GPIOA2) |
| 9 | D | MS1.8 (GPIOA3) |
| 8 | E | MS1.9 (GPIOA4) |
| 7 | F | MS1.10 (GPIOA5) |
| 1 | G | MS1.16 (NC) |
| 4 | MISO | MS1.13 (GPIOMISO), U1.15 (MISO) |
| 5 | MOSI | MS1.12 (GPIOMOSI), U1.16 (MOSI) |
| 3 | RX | MS1.14 (GPIORX) |
| 6 | SCK | MS1.11 (GPIOSCK), U1.13 (SCK) |
| 2 | TX | MS1.15 (GPIOTX) |

## JP4 · USB host controls

CS, GPX and IRQ reach U1. 5V_EN controls the boost and can link to GPOUT0 through SJ1.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5V_EN | IC1.2 (EN), R4.2, SJ1.2 |
| 2 | CS | JP1.7, MS1.22 (GPIO10), U1.14 (#SS) |
| 1 | GPX | U1.17 (GPX) |
| 3 | IRQ | JP1.8, MS1.21 (GPIO9), R2.2, U1.18 (INT) |

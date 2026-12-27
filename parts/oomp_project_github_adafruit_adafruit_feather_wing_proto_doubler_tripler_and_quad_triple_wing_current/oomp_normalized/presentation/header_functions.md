# Triple Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Shared Feather rows

Matching Feather positions share digital I/O, serial buses, battery and supply rails.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3V | JP2.15, JP3.15, JP6.15, MS2.2 (3V), MS3.2 (3V) |
| 5 | A | JP2.12, JP3.12, JP6.12, MS2.5 (GPIOA0), MS3.5 (GPIOA0) |
| 3 | AREF | JP2.14, JP3.14, JP6.14, MS2.3 (AREF), MS3.3 (AREF) |
| 6 | B | JP2.11, JP3.11, JP6.11, MS2.6 (GPIOA1), MS3.6 (GPIOA1) |
| 7 | C | JP2.10, JP3.10, JP6.10, MS2.7 (GPIOA2), MS3.7 (GPIOA2) |
| 8 | D | JP2.9, JP3.9, JP6.9, MS2.8 (GPIOA3), MS3.8 (GPIOA3) |
| 9 | E | JP2.8, JP3.8, JP6.8, MS2.9 (GPIOA4), MS3.9 (GPIOA4) |
| 27 | EN | JP1.2, JP4.2, JP5.2, MS2.27 (EN), MS3.27 (EN) |
| 10 | F | JP2.7, JP3.7, JP6.7, MS2.10 (GPIOA5), MS3.10 (GPIOA5) |
| 16 | G | JP2.1, JP3.1, JP6.1, MS2.16 (NC), MS3.16 (NC) |
| 4 | GND | JP2.13, JP3.13, JP6.13, MS2.4 (GND), MS3.4 (GND) |
| 20 | I | JP1.9, JP4.9, JP5.9, MS2.20 (GPIO6), MS3.20 (GPIO6) |
| 19 | J | JP1.10, JP4.10, JP5.10, MS2.19 (GPIO5), MS3.19 (GPIO5) |
| 21 | K | JP1.8, JP4.8, JP5.8, MS2.21 (GPIO9), MS3.21 (GPIO9) |
| 22 | L | JP1.7, JP4.7, JP5.7, MS2.22 (GPIO10), MS3.22 (GPIO10) |
| 23 | M | JP1.6, JP4.6, JP5.6, MS2.23 (GPIO11), MS3.23 (GPIO11) |
| 13 | MISO | JP2.4, JP3.4, JP6.4, MS2.13 (GPIOMISO), MS3.13 (GPIOMISO) |
| 12 | MOSI | JP2.5, JP3.5, JP6.5, MS2.12 (GPIOMOSI), MS3.12 (GPIOMOSI) |
| 24 | N | JP1.5, JP4.5, JP5.5, MS2.24 (GPIO12), MS3.24 (GPIO12) |
| 25 | O | JP1.4, JP4.4, JP5.4, MS2.25 (GPIO13), MS3.25 (GPIO13) |
| 1 | RESET | JP2.16, JP3.16, JP6.16, MS2.1 (~{RESET}), MS3.1 (~{RESET}) |
| 14 | RX | JP2.3, JP3.3, JP6.3, MS2.14 (GPIORX), MS3.14 (GPIORX) |
| 11 | SCK | JP2.6, JP3.6, JP6.6, MS2.11 (GPIOSCK), MS3.11 (GPIOSCK) |
| 18 | SCL | JP1.11, JP4.11, JP5.11, MS2.18 (GPIOSCL), MS3.18 (GPIOSCL) |
| 17 | SDA | JP1.12, JP4.12, JP5.12, MS2.17 (GPIOSDA), MS3.17 (GPIOSDA) |
| 15 | TX | JP2.2, JP3.2, JP6.2, MS2.15 (GPIOTX), MS3.15 (GPIOTX) |
| 26 | USB | JP1.3, JP4.3, JP5.3, MS2.26 (USB), MS3.26 (USB) |
| 28 | VBAT | JP1.1, JP4.1, JP5.1, MS2.28 (VBAT), MS3.28 (VBAT) |

## MS2 · Shared Feather rows

Matching Feather positions share digital I/O, serial buses, battery and supply rails.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3V | JP2.15, JP3.15, JP6.15, MS1.2 (3V), MS3.2 (3V) |
| 5 | A | JP2.12, JP3.12, JP6.12, MS1.5 (GPIOA0), MS3.5 (GPIOA0) |
| 3 | AREF | JP2.14, JP3.14, JP6.14, MS1.3 (AREF), MS3.3 (AREF) |
| 6 | B | JP2.11, JP3.11, JP6.11, MS1.6 (GPIOA1), MS3.6 (GPIOA1) |
| 7 | C | JP2.10, JP3.10, JP6.10, MS1.7 (GPIOA2), MS3.7 (GPIOA2) |
| 8 | D | JP2.9, JP3.9, JP6.9, MS1.8 (GPIOA3), MS3.8 (GPIOA3) |
| 9 | E | JP2.8, JP3.8, JP6.8, MS1.9 (GPIOA4), MS3.9 (GPIOA4) |
| 27 | EN | JP1.2, JP4.2, JP5.2, MS1.27 (EN), MS3.27 (EN) |
| 10 | F | JP2.7, JP3.7, JP6.7, MS1.10 (GPIOA5), MS3.10 (GPIOA5) |
| 16 | G | JP2.1, JP3.1, JP6.1, MS1.16 (NC), MS3.16 (NC) |
| 4 | GND | JP2.13, JP3.13, JP6.13, MS1.4 (GND), MS3.4 (GND) |
| 20 | I | JP1.9, JP4.9, JP5.9, MS1.20 (GPIO6), MS3.20 (GPIO6) |
| 19 | J | JP1.10, JP4.10, JP5.10, MS1.19 (GPIO5), MS3.19 (GPIO5) |
| 21 | K | JP1.8, JP4.8, JP5.8, MS1.21 (GPIO9), MS3.21 (GPIO9) |
| 22 | L | JP1.7, JP4.7, JP5.7, MS1.22 (GPIO10), MS3.22 (GPIO10) |
| 23 | M | JP1.6, JP4.6, JP5.6, MS1.23 (GPIO11), MS3.23 (GPIO11) |
| 13 | MISO | JP2.4, JP3.4, JP6.4, MS1.13 (GPIOMISO), MS3.13 (GPIOMISO) |
| 12 | MOSI | JP2.5, JP3.5, JP6.5, MS1.12 (GPIOMOSI), MS3.12 (GPIOMOSI) |
| 24 | N | JP1.5, JP4.5, JP5.5, MS1.24 (GPIO12), MS3.24 (GPIO12) |
| 25 | O | JP1.4, JP4.4, JP5.4, MS1.25 (GPIO13), MS3.25 (GPIO13) |
| 1 | RESET | JP2.16, JP3.16, JP6.16, MS1.1 (~{RESET}), MS3.1 (~{RESET}) |
| 14 | RX | JP2.3, JP3.3, JP6.3, MS1.14 (GPIORX), MS3.14 (GPIORX) |
| 11 | SCK | JP2.6, JP3.6, JP6.6, MS1.11 (GPIOSCK), MS3.11 (GPIOSCK) |
| 18 | SCL | JP1.11, JP4.11, JP5.11, MS1.18 (GPIOSCL), MS3.18 (GPIOSCL) |
| 17 | SDA | JP1.12, JP4.12, JP5.12, MS1.17 (GPIOSDA), MS3.17 (GPIOSDA) |
| 15 | TX | JP2.2, JP3.2, JP6.2, MS1.15 (GPIOTX), MS3.15 (GPIOTX) |
| 26 | USB | JP1.3, JP4.3, JP5.3, MS1.26 (USB), MS3.26 (USB) |
| 28 | VBAT | JP1.1, JP4.1, JP5.1, MS1.28 (VBAT), MS3.28 (VBAT) |

## MS3 · Shared Feather rows

Matching Feather positions share digital I/O, serial buses, battery and supply rails.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3V | JP2.15, JP3.15, JP6.15, MS1.2 (3V), MS2.2 (3V) |
| 5 | A | JP2.12, JP3.12, JP6.12, MS1.5 (GPIOA0), MS2.5 (GPIOA0) |
| 3 | AREF | JP2.14, JP3.14, JP6.14, MS1.3 (AREF), MS2.3 (AREF) |
| 6 | B | JP2.11, JP3.11, JP6.11, MS1.6 (GPIOA1), MS2.6 (GPIOA1) |
| 7 | C | JP2.10, JP3.10, JP6.10, MS1.7 (GPIOA2), MS2.7 (GPIOA2) |
| 8 | D | JP2.9, JP3.9, JP6.9, MS1.8 (GPIOA3), MS2.8 (GPIOA3) |
| 9 | E | JP2.8, JP3.8, JP6.8, MS1.9 (GPIOA4), MS2.9 (GPIOA4) |
| 27 | EN | JP1.2, JP4.2, JP5.2, MS1.27 (EN), MS2.27 (EN) |
| 10 | F | JP2.7, JP3.7, JP6.7, MS1.10 (GPIOA5), MS2.10 (GPIOA5) |
| 16 | G | JP2.1, JP3.1, JP6.1, MS1.16 (NC), MS2.16 (NC) |
| 4 | GND | JP2.13, JP3.13, JP6.13, MS1.4 (GND), MS2.4 (GND) |
| 20 | I | JP1.9, JP4.9, JP5.9, MS1.20 (GPIO6), MS2.20 (GPIO6) |
| 19 | J | JP1.10, JP4.10, JP5.10, MS1.19 (GPIO5), MS2.19 (GPIO5) |
| 21 | K | JP1.8, JP4.8, JP5.8, MS1.21 (GPIO9), MS2.21 (GPIO9) |
| 22 | L | JP1.7, JP4.7, JP5.7, MS1.22 (GPIO10), MS2.22 (GPIO10) |
| 23 | M | JP1.6, JP4.6, JP5.6, MS1.23 (GPIO11), MS2.23 (GPIO11) |
| 13 | MISO | JP2.4, JP3.4, JP6.4, MS1.13 (GPIOMISO), MS2.13 (GPIOMISO) |
| 12 | MOSI | JP2.5, JP3.5, JP6.5, MS1.12 (GPIOMOSI), MS2.12 (GPIOMOSI) |
| 24 | N | JP1.5, JP4.5, JP5.5, MS1.24 (GPIO12), MS2.24 (GPIO12) |
| 25 | O | JP1.4, JP4.4, JP5.4, MS1.25 (GPIO13), MS2.25 (GPIO13) |
| 1 | RESET | JP2.16, JP3.16, JP6.16, MS1.1 (~{RESET}), MS2.1 (~{RESET}) |
| 14 | RX | JP2.3, JP3.3, JP6.3, MS1.14 (GPIORX), MS2.14 (GPIORX) |
| 11 | SCK | JP2.6, JP3.6, JP6.6, MS1.11 (GPIOSCK), MS2.11 (GPIOSCK) |
| 18 | SCL | JP1.11, JP4.11, JP5.11, MS1.18 (GPIOSCL), MS2.18 (GPIOSCL) |
| 17 | SDA | JP1.12, JP4.12, JP5.12, MS1.17 (GPIOSDA), MS2.17 (GPIOSDA) |
| 15 | TX | JP2.2, JP3.2, JP6.2, MS1.15 (GPIOTX), MS2.15 (GPIOTX) |
| 26 | USB | JP1.3, JP4.3, JP5.3, MS1.26 (USB), MS2.26 (USB) |
| 28 | VBAT | JP1.1, JP4.1, JP5.1, MS1.28 (VBAT), MS2.28 (VBAT) |

## JP1 · Feather bus row

SCL and SDA share the host row with GPIO, EN, USB and VBAT.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | EN | JP4.2, JP5.2, MS1.27 (EN), MS2.27 (EN), MS3.27 (EN) |
| 9 | I | JP4.9, JP5.9, MS1.20 (GPIO6), MS2.20 (GPIO6), MS3.20 (GPIO6) |
| 10 | J | JP4.10, JP5.10, MS1.19 (GPIO5), MS2.19 (GPIO5), MS3.19 (GPIO5) |
| 8 | K | JP4.8, JP5.8, MS1.21 (GPIO9), MS2.21 (GPIO9), MS3.21 (GPIO9) |
| 7 | L | JP4.7, JP5.7, MS1.22 (GPIO10), MS2.22 (GPIO10), MS3.22 (GPIO10) |
| 6 | M | JP4.6, JP5.6, MS1.23 (GPIO11), MS2.23 (GPIO11), MS3.23 (GPIO11) |
| 5 | N | JP4.5, JP5.5, MS1.24 (GPIO12), MS2.24 (GPIO12), MS3.24 (GPIO12) |
| 4 | O | JP4.4, JP5.4, MS1.25 (GPIO13), MS2.25 (GPIO13), MS3.25 (GPIO13) |
| 11 | SCL | JP4.11, JP5.11, MS1.18 (GPIOSCL), MS2.18 (GPIOSCL), MS3.18 (GPIOSCL) |
| 12 | SDA | JP4.12, JP5.12, MS1.17 (GPIOSDA), MS2.17 (GPIOSDA), MS3.17 (GPIOSDA) |
| 3 | USB | JP4.3, JP5.3, MS1.26 (USB), MS2.26 (USB), MS3.26 (USB) |
| 1 | VBAT | JP4.1, JP5.1, MS1.28 (VBAT), MS2.28 (VBAT), MS3.28 (VBAT) |

## JP4 · Feather bus row

SCL and SDA share the host row with GPIO, EN, USB and VBAT.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | EN | JP1.2, JP5.2, MS1.27 (EN), MS2.27 (EN), MS3.27 (EN) |
| 9 | I | JP1.9, JP5.9, MS1.20 (GPIO6), MS2.20 (GPIO6), MS3.20 (GPIO6) |
| 10 | J | JP1.10, JP5.10, MS1.19 (GPIO5), MS2.19 (GPIO5), MS3.19 (GPIO5) |
| 8 | K | JP1.8, JP5.8, MS1.21 (GPIO9), MS2.21 (GPIO9), MS3.21 (GPIO9) |
| 7 | L | JP1.7, JP5.7, MS1.22 (GPIO10), MS2.22 (GPIO10), MS3.22 (GPIO10) |
| 6 | M | JP1.6, JP5.6, MS1.23 (GPIO11), MS2.23 (GPIO11), MS3.23 (GPIO11) |
| 5 | N | JP1.5, JP5.5, MS1.24 (GPIO12), MS2.24 (GPIO12), MS3.24 (GPIO12) |
| 4 | O | JP1.4, JP5.4, MS1.25 (GPIO13), MS2.25 (GPIO13), MS3.25 (GPIO13) |
| 11 | SCL | JP1.11, JP5.11, MS1.18 (GPIOSCL), MS2.18 (GPIOSCL), MS3.18 (GPIOSCL) |
| 12 | SDA | JP1.12, JP5.12, MS1.17 (GPIOSDA), MS2.17 (GPIOSDA), MS3.17 (GPIOSDA) |
| 3 | USB | JP1.3, JP5.3, MS1.26 (USB), MS2.26 (USB), MS3.26 (USB) |
| 1 | VBAT | JP1.1, JP5.1, MS1.28 (VBAT), MS2.28 (VBAT), MS3.28 (VBAT) |

## JP5 · Feather bus row

SCL and SDA share the host row with GPIO, EN, USB and VBAT.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | EN | JP1.2, JP4.2, MS1.27 (EN), MS2.27 (EN), MS3.27 (EN) |
| 9 | I | JP1.9, JP4.9, MS1.20 (GPIO6), MS2.20 (GPIO6), MS3.20 (GPIO6) |
| 10 | J | JP1.10, JP4.10, MS1.19 (GPIO5), MS2.19 (GPIO5), MS3.19 (GPIO5) |
| 8 | K | JP1.8, JP4.8, MS1.21 (GPIO9), MS2.21 (GPIO9), MS3.21 (GPIO9) |
| 7 | L | JP1.7, JP4.7, MS1.22 (GPIO10), MS2.22 (GPIO10), MS3.22 (GPIO10) |
| 6 | M | JP1.6, JP4.6, MS1.23 (GPIO11), MS2.23 (GPIO11), MS3.23 (GPIO11) |
| 5 | N | JP1.5, JP4.5, MS1.24 (GPIO12), MS2.24 (GPIO12), MS3.24 (GPIO12) |
| 4 | O | JP1.4, JP4.4, MS1.25 (GPIO13), MS2.25 (GPIO13), MS3.25 (GPIO13) |
| 11 | SCL | JP1.11, JP4.11, MS1.18 (GPIOSCL), MS2.18 (GPIOSCL), MS3.18 (GPIOSCL) |
| 12 | SDA | JP1.12, JP4.12, MS1.17 (GPIOSDA), MS2.17 (GPIOSDA), MS3.17 (GPIOSDA) |
| 3 | USB | JP1.3, JP4.3, MS1.26 (USB), MS2.26 (USB), MS3.26 (USB) |
| 1 | VBAT | JP1.1, JP4.1, MS1.28 (VBAT), MS2.28 (VBAT), MS3.28 (VBAT) |

## JP2 · Feather signal row

SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3V | JP3.15, JP6.15, MS1.2 (3V), MS2.2 (3V), MS3.2 (3V) |
| 12 | A | JP3.12, JP6.12, MS1.5 (GPIOA0), MS2.5 (GPIOA0), MS3.5 (GPIOA0) |
| 14 | AREF | JP3.14, JP6.14, MS1.3 (AREF), MS2.3 (AREF), MS3.3 (AREF) |
| 11 | B | JP3.11, JP6.11, MS1.6 (GPIOA1), MS2.6 (GPIOA1), MS3.6 (GPIOA1) |
| 10 | C | JP3.10, JP6.10, MS1.7 (GPIOA2), MS2.7 (GPIOA2), MS3.7 (GPIOA2) |
| 9 | D | JP3.9, JP6.9, MS1.8 (GPIOA3), MS2.8 (GPIOA3), MS3.8 (GPIOA3) |
| 8 | E | JP3.8, JP6.8, MS1.9 (GPIOA4), MS2.9 (GPIOA4), MS3.9 (GPIOA4) |
| 7 | F | JP3.7, JP6.7, MS1.10 (GPIOA5), MS2.10 (GPIOA5), MS3.10 (GPIOA5) |
| 1 | G | JP3.1, JP6.1, MS1.16 (NC), MS2.16 (NC), MS3.16 (NC) |
| 13 | GND | JP3.13, JP6.13, MS1.4 (GND), MS2.4 (GND), MS3.4 (GND) |
| 4 | MISO | JP3.4, JP6.4, MS1.13 (GPIOMISO), MS2.13 (GPIOMISO), MS3.13 (GPIOMISO) |
| 5 | MOSI | JP3.5, JP6.5, MS1.12 (GPIOMOSI), MS2.12 (GPIOMOSI), MS3.12 (GPIOMOSI) |
| 16 | RESET | JP3.16, JP6.16, MS1.1 (~{RESET}), MS2.1 (~{RESET}), MS3.1 (~{RESET}) |
| 3 | RX | JP3.3, JP6.3, MS1.14 (GPIORX), MS2.14 (GPIORX), MS3.14 (GPIORX) |
| 6 | SCK | JP3.6, JP6.6, MS1.11 (GPIOSCK), MS2.11 (GPIOSCK), MS3.11 (GPIOSCK) |
| 2 | TX | JP3.2, JP6.2, MS1.15 (GPIOTX), MS2.15 (GPIOTX), MS3.15 (GPIOTX) |

## JP3 · Feather signal row

SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3V | JP2.15, JP6.15, MS1.2 (3V), MS2.2 (3V), MS3.2 (3V) |
| 12 | A | JP2.12, JP6.12, MS1.5 (GPIOA0), MS2.5 (GPIOA0), MS3.5 (GPIOA0) |
| 14 | AREF | JP2.14, JP6.14, MS1.3 (AREF), MS2.3 (AREF), MS3.3 (AREF) |
| 11 | B | JP2.11, JP6.11, MS1.6 (GPIOA1), MS2.6 (GPIOA1), MS3.6 (GPIOA1) |
| 10 | C | JP2.10, JP6.10, MS1.7 (GPIOA2), MS2.7 (GPIOA2), MS3.7 (GPIOA2) |
| 9 | D | JP2.9, JP6.9, MS1.8 (GPIOA3), MS2.8 (GPIOA3), MS3.8 (GPIOA3) |
| 8 | E | JP2.8, JP6.8, MS1.9 (GPIOA4), MS2.9 (GPIOA4), MS3.9 (GPIOA4) |
| 7 | F | JP2.7, JP6.7, MS1.10 (GPIOA5), MS2.10 (GPIOA5), MS3.10 (GPIOA5) |
| 1 | G | JP2.1, JP6.1, MS1.16 (NC), MS2.16 (NC), MS3.16 (NC) |
| 13 | GND | JP2.13, JP6.13, MS1.4 (GND), MS2.4 (GND), MS3.4 (GND) |
| 4 | MISO | JP2.4, JP6.4, MS1.13 (GPIOMISO), MS2.13 (GPIOMISO), MS3.13 (GPIOMISO) |
| 5 | MOSI | JP2.5, JP6.5, MS1.12 (GPIOMOSI), MS2.12 (GPIOMOSI), MS3.12 (GPIOMOSI) |
| 16 | RESET | JP2.16, JP6.16, MS1.1 (~{RESET}), MS2.1 (~{RESET}), MS3.1 (~{RESET}) |
| 3 | RX | JP2.3, JP6.3, MS1.14 (GPIORX), MS2.14 (GPIORX), MS3.14 (GPIORX) |
| 6 | SCK | JP2.6, JP6.6, MS1.11 (GPIOSCK), MS2.11 (GPIOSCK), MS3.11 (GPIOSCK) |
| 2 | TX | JP2.2, JP6.2, MS1.15 (GPIOTX), MS2.15 (GPIOTX), MS3.15 (GPIOTX) |

## JP6 · Feather signal row

SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3V | JP2.15, JP3.15, MS1.2 (3V), MS2.2 (3V), MS3.2 (3V) |
| 12 | A | JP2.12, JP3.12, MS1.5 (GPIOA0), MS2.5 (GPIOA0), MS3.5 (GPIOA0) |
| 14 | AREF | JP2.14, JP3.14, MS1.3 (AREF), MS2.3 (AREF), MS3.3 (AREF) |
| 11 | B | JP2.11, JP3.11, MS1.6 (GPIOA1), MS2.6 (GPIOA1), MS3.6 (GPIOA1) |
| 10 | C | JP2.10, JP3.10, MS1.7 (GPIOA2), MS2.7 (GPIOA2), MS3.7 (GPIOA2) |
| 9 | D | JP2.9, JP3.9, MS1.8 (GPIOA3), MS2.8 (GPIOA3), MS3.8 (GPIOA3) |
| 8 | E | JP2.8, JP3.8, MS1.9 (GPIOA4), MS2.9 (GPIOA4), MS3.9 (GPIOA4) |
| 7 | F | JP2.7, JP3.7, MS1.10 (GPIOA5), MS2.10 (GPIOA5), MS3.10 (GPIOA5) |
| 1 | G | JP2.1, JP3.1, MS1.16 (NC), MS2.16 (NC), MS3.16 (NC) |
| 13 | GND | JP2.13, JP3.13, MS1.4 (GND), MS2.4 (GND), MS3.4 (GND) |
| 4 | MISO | JP2.4, JP3.4, MS1.13 (GPIOMISO), MS2.13 (GPIOMISO), MS3.13 (GPIOMISO) |
| 5 | MOSI | JP2.5, JP3.5, MS1.12 (GPIOMOSI), MS2.12 (GPIOMOSI), MS3.12 (GPIOMOSI) |
| 16 | RESET | JP2.16, JP3.16, MS1.1 (~{RESET}), MS2.1 (~{RESET}), MS3.1 (~{RESET}) |
| 3 | RX | JP2.3, JP3.3, MS1.14 (GPIORX), MS2.14 (GPIORX), MS3.14 (GPIORX) |
| 6 | SCK | JP2.6, JP3.6, MS1.11 (GPIOSCK), MS2.11 (GPIOSCK), MS3.11 (GPIOSCK) |
| 2 | TX | JP2.2, JP3.2, MS1.15 (GPIOTX), MS2.15 (GPIOTX), MS3.15 (GPIOTX) |

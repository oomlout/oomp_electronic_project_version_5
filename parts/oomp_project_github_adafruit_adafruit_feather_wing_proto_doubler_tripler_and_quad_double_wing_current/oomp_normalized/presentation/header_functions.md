# Double Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Shared Feather rows

Matching Feather positions share digital I/O, serial buses, battery and supply rails.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3V | JP2.15, JP3.15, MS2.2 (3V) |
| 4 | GND | JP2.13, JP3.13, MS2.4 (GND) |
| 3 | Net-(MS1-AREF) | JP2.14, JP3.14, MS2.3 (AREF) |
| 27 | Net-(MS1-EN) | JP1.2, JP4.2, MS2.27 (EN) |
| 19 | Net-(MS1-GPIO5) | JP1.10, JP4.10, MS2.19 (GPIO5) |
| 20 | Net-(MS1-GPIO6) | JP1.9, JP4.9, MS2.20 (GPIO6) |
| 21 | Net-(MS1-GPIO9) | JP1.8, JP4.8, MS2.21 (GPIO9) |
| 22 | Net-(MS1-GPIO10) | JP1.7, JP4.7, MS2.22 (GPIO10) |
| 23 | Net-(MS1-GPIO11) | JP1.6, JP4.6, MS2.23 (GPIO11) |
| 24 | Net-(MS1-GPIO12) | JP1.5, JP4.5, MS2.24 (GPIO12) |
| 25 | Net-(MS1-GPIO13) | JP1.4, JP4.4, MS2.25 (GPIO13) |
| 5 | Net-(MS1-GPIOA0) | JP2.12, JP3.12, MS2.5 (GPIOA0) |
| 6 | Net-(MS1-GPIOA1) | JP2.11, JP3.11, MS2.6 (GPIOA1) |
| 7 | Net-(MS1-GPIOA2) | JP2.10, JP3.10, MS2.7 (GPIOA2) |
| 8 | Net-(MS1-GPIOA3) | JP2.9, JP3.9, MS2.8 (GPIOA3) |
| 9 | Net-(MS1-GPIOA4) | JP2.8, JP3.8, MS2.9 (GPIOA4) |
| 10 | Net-(MS1-GPIOA5) | JP2.7, JP3.7, MS2.10 (GPIOA5) |
| 13 | Net-(MS1-GPIOMISO) | JP2.4, JP3.4, MS2.13 (GPIOMISO) |
| 12 | Net-(MS1-GPIOMOSI) | JP2.5, JP3.5, MS2.12 (GPIOMOSI) |
| 14 | Net-(MS1-GPIORX) | JP2.3, JP3.3, MS2.14 (GPIORX) |
| 11 | Net-(MS1-GPIOSCK) | JP2.6, JP3.6, MS2.11 (GPIOSCK) |
| 18 | Net-(MS1-GPIOSCL) | JP1.11, JP4.11, MS2.18 (GPIOSCL) |
| 17 | Net-(MS1-GPIOSDA) | JP1.12, JP4.12, MS2.17 (GPIOSDA) |
| 15 | Net-(MS1-GPIOTX) | JP2.2, JP3.2, MS2.15 (GPIOTX) |
| 16 | Net-(MS1-NC) | JP2.1, JP3.1, MS2.16 (NC) |
| 1 | Net-(MS1-~{RESET}) | JP2.16, JP3.16, MS2.1 (~{RESET}) |
| 26 | USB | JP1.3, JP4.3, MS2.26 (USB) |
| 28 | VBAT | JP1.1, JP4.1, MS2.28 (VBAT) |

## MS2 · Shared Feather rows

Matching Feather positions share digital I/O, serial buses, battery and supply rails.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3V | JP2.15, JP3.15, MS1.2 (3V) |
| 4 | GND | JP2.13, JP3.13, MS1.4 (GND) |
| 3 | Net-(MS1-AREF) | JP2.14, JP3.14, MS1.3 (AREF) |
| 27 | Net-(MS1-EN) | JP1.2, JP4.2, MS1.27 (EN) |
| 19 | Net-(MS1-GPIO5) | JP1.10, JP4.10, MS1.19 (GPIO5) |
| 20 | Net-(MS1-GPIO6) | JP1.9, JP4.9, MS1.20 (GPIO6) |
| 21 | Net-(MS1-GPIO9) | JP1.8, JP4.8, MS1.21 (GPIO9) |
| 22 | Net-(MS1-GPIO10) | JP1.7, JP4.7, MS1.22 (GPIO10) |
| 23 | Net-(MS1-GPIO11) | JP1.6, JP4.6, MS1.23 (GPIO11) |
| 24 | Net-(MS1-GPIO12) | JP1.5, JP4.5, MS1.24 (GPIO12) |
| 25 | Net-(MS1-GPIO13) | JP1.4, JP4.4, MS1.25 (GPIO13) |
| 5 | Net-(MS1-GPIOA0) | JP2.12, JP3.12, MS1.5 (GPIOA0) |
| 6 | Net-(MS1-GPIOA1) | JP2.11, JP3.11, MS1.6 (GPIOA1) |
| 7 | Net-(MS1-GPIOA2) | JP2.10, JP3.10, MS1.7 (GPIOA2) |
| 8 | Net-(MS1-GPIOA3) | JP2.9, JP3.9, MS1.8 (GPIOA3) |
| 9 | Net-(MS1-GPIOA4) | JP2.8, JP3.8, MS1.9 (GPIOA4) |
| 10 | Net-(MS1-GPIOA5) | JP2.7, JP3.7, MS1.10 (GPIOA5) |
| 13 | Net-(MS1-GPIOMISO) | JP2.4, JP3.4, MS1.13 (GPIOMISO) |
| 12 | Net-(MS1-GPIOMOSI) | JP2.5, JP3.5, MS1.12 (GPIOMOSI) |
| 14 | Net-(MS1-GPIORX) | JP2.3, JP3.3, MS1.14 (GPIORX) |
| 11 | Net-(MS1-GPIOSCK) | JP2.6, JP3.6, MS1.11 (GPIOSCK) |
| 18 | Net-(MS1-GPIOSCL) | JP1.11, JP4.11, MS1.18 (GPIOSCL) |
| 17 | Net-(MS1-GPIOSDA) | JP1.12, JP4.12, MS1.17 (GPIOSDA) |
| 15 | Net-(MS1-GPIOTX) | JP2.2, JP3.2, MS1.15 (GPIOTX) |
| 16 | Net-(MS1-NC) | JP2.1, JP3.1, MS1.16 (NC) |
| 1 | Net-(MS1-~{RESET}) | JP2.16, JP3.16, MS1.1 (~{RESET}) |
| 26 | USB | JP1.3, JP4.3, MS1.26 (USB) |
| 28 | VBAT | JP1.1, JP4.1, MS1.28 (VBAT) |

## JP1 · Feather bus row

SCL and SDA share the host row with GPIO, EN, USB and VBAT.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | Net-(MS1-EN) | JP4.2, MS1.27 (EN), MS2.27 (EN) |
| 10 | Net-(MS1-GPIO5) | JP4.10, MS1.19 (GPIO5), MS2.19 (GPIO5) |
| 9 | Net-(MS1-GPIO6) | JP4.9, MS1.20 (GPIO6), MS2.20 (GPIO6) |
| 8 | Net-(MS1-GPIO9) | JP4.8, MS1.21 (GPIO9), MS2.21 (GPIO9) |
| 7 | Net-(MS1-GPIO10) | JP4.7, MS1.22 (GPIO10), MS2.22 (GPIO10) |
| 6 | Net-(MS1-GPIO11) | JP4.6, MS1.23 (GPIO11), MS2.23 (GPIO11) |
| 5 | Net-(MS1-GPIO12) | JP4.5, MS1.24 (GPIO12), MS2.24 (GPIO12) |
| 4 | Net-(MS1-GPIO13) | JP4.4, MS1.25 (GPIO13), MS2.25 (GPIO13) |
| 11 | Net-(MS1-GPIOSCL) | JP4.11, MS1.18 (GPIOSCL), MS2.18 (GPIOSCL) |
| 12 | Net-(MS1-GPIOSDA) | JP4.12, MS1.17 (GPIOSDA), MS2.17 (GPIOSDA) |
| 3 | USB | JP4.3, MS1.26 (USB), MS2.26 (USB) |
| 1 | VBAT | JP4.1, MS1.28 (VBAT), MS2.28 (VBAT) |

## JP4 · Feather bus row

SCL and SDA share the host row with GPIO, EN, USB and VBAT.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | Net-(MS1-EN) | JP1.2, MS1.27 (EN), MS2.27 (EN) |
| 10 | Net-(MS1-GPIO5) | JP1.10, MS1.19 (GPIO5), MS2.19 (GPIO5) |
| 9 | Net-(MS1-GPIO6) | JP1.9, MS1.20 (GPIO6), MS2.20 (GPIO6) |
| 8 | Net-(MS1-GPIO9) | JP1.8, MS1.21 (GPIO9), MS2.21 (GPIO9) |
| 7 | Net-(MS1-GPIO10) | JP1.7, MS1.22 (GPIO10), MS2.22 (GPIO10) |
| 6 | Net-(MS1-GPIO11) | JP1.6, MS1.23 (GPIO11), MS2.23 (GPIO11) |
| 5 | Net-(MS1-GPIO12) | JP1.5, MS1.24 (GPIO12), MS2.24 (GPIO12) |
| 4 | Net-(MS1-GPIO13) | JP1.4, MS1.25 (GPIO13), MS2.25 (GPIO13) |
| 11 | Net-(MS1-GPIOSCL) | JP1.11, MS1.18 (GPIOSCL), MS2.18 (GPIOSCL) |
| 12 | Net-(MS1-GPIOSDA) | JP1.12, MS1.17 (GPIOSDA), MS2.17 (GPIOSDA) |
| 3 | USB | JP1.3, MS1.26 (USB), MS2.26 (USB) |
| 1 | VBAT | JP1.1, MS1.28 (VBAT), MS2.28 (VBAT) |

## JP2 · Feather signal row

SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3V | JP3.15, MS1.2 (3V), MS2.2 (3V) |
| 13 | GND | JP3.13, MS1.4 (GND), MS2.4 (GND) |
| 14 | Net-(MS1-AREF) | JP3.14, MS1.3 (AREF), MS2.3 (AREF) |
| 12 | Net-(MS1-GPIOA0) | JP3.12, MS1.5 (GPIOA0), MS2.5 (GPIOA0) |
| 11 | Net-(MS1-GPIOA1) | JP3.11, MS1.6 (GPIOA1), MS2.6 (GPIOA1) |
| 10 | Net-(MS1-GPIOA2) | JP3.10, MS1.7 (GPIOA2), MS2.7 (GPIOA2) |
| 9 | Net-(MS1-GPIOA3) | JP3.9, MS1.8 (GPIOA3), MS2.8 (GPIOA3) |
| 8 | Net-(MS1-GPIOA4) | JP3.8, MS1.9 (GPIOA4), MS2.9 (GPIOA4) |
| 7 | Net-(MS1-GPIOA5) | JP3.7, MS1.10 (GPIOA5), MS2.10 (GPIOA5) |
| 4 | Net-(MS1-GPIOMISO) | JP3.4, MS1.13 (GPIOMISO), MS2.13 (GPIOMISO) |
| 5 | Net-(MS1-GPIOMOSI) | JP3.5, MS1.12 (GPIOMOSI), MS2.12 (GPIOMOSI) |
| 3 | Net-(MS1-GPIORX) | JP3.3, MS1.14 (GPIORX), MS2.14 (GPIORX) |
| 6 | Net-(MS1-GPIOSCK) | JP3.6, MS1.11 (GPIOSCK), MS2.11 (GPIOSCK) |
| 2 | Net-(MS1-GPIOTX) | JP3.2, MS1.15 (GPIOTX), MS2.15 (GPIOTX) |
| 1 | Net-(MS1-NC) | JP3.1, MS1.16 (NC), MS2.16 (NC) |
| 16 | Net-(MS1-~{RESET}) | JP3.16, MS1.1 (~{RESET}), MS2.1 (~{RESET}) |

## JP3 · Feather signal row

SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3V | JP2.15, MS1.2 (3V), MS2.2 (3V) |
| 13 | GND | JP2.13, MS1.4 (GND), MS2.4 (GND) |
| 14 | Net-(MS1-AREF) | JP2.14, MS1.3 (AREF), MS2.3 (AREF) |
| 12 | Net-(MS1-GPIOA0) | JP2.12, MS1.5 (GPIOA0), MS2.5 (GPIOA0) |
| 11 | Net-(MS1-GPIOA1) | JP2.11, MS1.6 (GPIOA1), MS2.6 (GPIOA1) |
| 10 | Net-(MS1-GPIOA2) | JP2.10, MS1.7 (GPIOA2), MS2.7 (GPIOA2) |
| 9 | Net-(MS1-GPIOA3) | JP2.9, MS1.8 (GPIOA3), MS2.8 (GPIOA3) |
| 8 | Net-(MS1-GPIOA4) | JP2.8, MS1.9 (GPIOA4), MS2.9 (GPIOA4) |
| 7 | Net-(MS1-GPIOA5) | JP2.7, MS1.10 (GPIOA5), MS2.10 (GPIOA5) |
| 4 | Net-(MS1-GPIOMISO) | JP2.4, MS1.13 (GPIOMISO), MS2.13 (GPIOMISO) |
| 5 | Net-(MS1-GPIOMOSI) | JP2.5, MS1.12 (GPIOMOSI), MS2.12 (GPIOMOSI) |
| 3 | Net-(MS1-GPIORX) | JP2.3, MS1.14 (GPIORX), MS2.14 (GPIORX) |
| 6 | Net-(MS1-GPIOSCK) | JP2.6, MS1.11 (GPIOSCK), MS2.11 (GPIOSCK) |
| 2 | Net-(MS1-GPIOTX) | JP2.2, MS1.15 (GPIOTX), MS2.15 (GPIOTX) |
| 1 | Net-(MS1-NC) | JP2.1, MS1.16 (NC), MS2.16 (NC) |
| 16 | Net-(MS1-~{RESET}) | JP2.16, MS1.1 (~{RESET}), MS2.1 (~{RESET}) |

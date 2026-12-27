# Proto Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Feather bus

SCL, SDA and GPIO contacts share MS1 alongside EN and USB.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | Net-(MS1-EN) | MS1.27 (EN) |
| 10 | Net-(MS1-GPIO5) | MS1.19 (GPIO5) |
| 9 | Net-(MS1-GPIO6) | MS1.20 (GPIO6) |
| 8 | Net-(MS1-GPIO9) | MS1.21 (GPIO9) |
| 7 | Net-(MS1-GPIO10) | MS1.22 (GPIO10) |
| 6 | Net-(MS1-GPIO11) | MS1.23 (GPIO11) |
| 5 | Net-(MS1-GPIO12) | MS1.24 (GPIO12) |
| 4 | Net-(MS1-GPIO13) | MS1.25 (GPIO13) |
| 11 | Net-(MS1-GPIOSCL) | MS1.18 (GPIOSCL) |
| 12 | Net-(MS1-GPIOSDA) | MS1.17 (GPIOSDA) |
| 3 | USB | MS1.26 (USB) |
| 1 | VBAT | MS1.28 (VBAT) |

## JP3 · Feather I/O

SPI, RX, TX and analog contacts pass directly to MS1 along with reset and power.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3V | MS1.2 (3V) |
| 14 | AREF | MS1.3 (AREF) |
| 13 | GND | MS1.4 (GND) |
| 12 | Net-(MS1-GPIOA0) | MS1.5 (GPIOA0) |
| 11 | Net-(MS1-GPIOA1) | MS1.6 (GPIOA1) |
| 10 | Net-(MS1-GPIOA2) | MS1.7 (GPIOA2) |
| 9 | Net-(MS1-GPIOA3) | MS1.8 (GPIOA3) |
| 8 | Net-(MS1-GPIOA4) | MS1.9 (GPIOA4) |
| 7 | Net-(MS1-GPIOA5) | MS1.10 (GPIOA5) |
| 4 | Net-(MS1-GPIOMISO) | MS1.13 (GPIOMISO) |
| 5 | Net-(MS1-GPIOMOSI) | MS1.12 (GPIOMOSI) |
| 3 | Net-(MS1-GPIORX) | MS1.14 (GPIORX) |
| 6 | Net-(MS1-GPIOSCK) | MS1.11 (GPIOSCK) |
| 2 | Net-(MS1-GPIOTX) | MS1.15 (GPIOTX) |
| 1 | Net-(MS1-NC) | MS1.16 (NC) |
| 16 | Net-(MS1-~{RESET}) | MS1.1 (~{RESET}) |

## MS1 · Feather host

Signal and rail contacts pass to JP1 and JP3.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3V | JP3.15 |
| 3 | AREF | JP3.14 |
| 4 | GND | JP3.13 |
| 27 | Net-(MS1-EN) | JP1.2 |
| 19 | Net-(MS1-GPIO5) | JP1.10 |
| 20 | Net-(MS1-GPIO6) | JP1.9 |
| 21 | Net-(MS1-GPIO9) | JP1.8 |
| 22 | Net-(MS1-GPIO10) | JP1.7 |
| 23 | Net-(MS1-GPIO11) | JP1.6 |
| 24 | Net-(MS1-GPIO12) | JP1.5 |
| 25 | Net-(MS1-GPIO13) | JP1.4 |
| 5 | Net-(MS1-GPIOA0) | JP3.12 |
| 6 | Net-(MS1-GPIOA1) | JP3.11 |
| 7 | Net-(MS1-GPIOA2) | JP3.10 |
| 8 | Net-(MS1-GPIOA3) | JP3.9 |
| 9 | Net-(MS1-GPIOA4) | JP3.8 |
| 10 | Net-(MS1-GPIOA5) | JP3.7 |
| 13 | Net-(MS1-GPIOMISO) | JP3.4 |
| 12 | Net-(MS1-GPIOMOSI) | JP3.5 |
| 14 | Net-(MS1-GPIORX) | JP3.3 |
| 11 | Net-(MS1-GPIOSCK) | JP3.6 |
| 18 | Net-(MS1-GPIOSCL) | JP1.11 |
| 17 | Net-(MS1-GPIOSDA) | JP1.12 |
| 15 | Net-(MS1-GPIOTX) | JP3.2 |
| 16 | Net-(MS1-NC) | JP3.1 |
| 1 | Net-(MS1-~{RESET}) | JP3.16 |
| 26 | USB | JP1.3 |
| 28 | VBAT | JP1.1 |

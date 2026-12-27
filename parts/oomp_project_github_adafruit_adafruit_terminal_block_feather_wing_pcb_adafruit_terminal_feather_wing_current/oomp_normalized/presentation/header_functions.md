# Adafruit Terminal Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Feather terminal adapter

Feather pins fan out to terminal groups including SCL and SDA. S2 can ground ENABLE.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3V | JP3.15, X1.1, X3.1, X3.2 |
| 3 | AREF | JP3.14, X5.3 |
| 27 | ENABLE | JP1.2, S2.3 (O), X10.1 |
| 4 | GND | JP3.13, S2.2 (P), X5.2, X9.1, X9.2 |
| 19 | Net-(MS1-GPIO5) | JP1.10, X12.3 |
| 20 | Net-(MS1-GPIO6) | JP1.9, X12.2 |
| 21 | Net-(MS1-GPIO9) | JP1.8, X12.1 |
| 22 | Net-(MS1-GPIO10) | JP1.7, X11.3 |
| 23 | Net-(MS1-GPIO11) | JP1.6, X11.2 |
| 24 | Net-(MS1-GPIO12) | JP1.5, X11.1 |
| 25 | Net-(MS1-GPIO13) | JP1.4, X10.3 |
| 5 | Net-(MS1-GPIOA0) | JP3.12, X5.1 |
| 6 | Net-(MS1-GPIOA1) | JP3.11, X6.3 |
| 7 | Net-(MS1-GPIOA2) | JP3.10, X6.2 |
| 8 | Net-(MS1-GPIOA3) | JP3.9, X6.1 |
| 9 | Net-(MS1-GPIOA4) | JP3.8, X7.3 |
| 10 | Net-(MS1-GPIOA5) | JP3.7, X7.2 |
| 13 | Net-(MS1-GPIOMISO) | JP3.4, X8.2 |
| 12 | Net-(MS1-GPIOMOSI) | JP3.5, X8.3 |
| 14 | Net-(MS1-GPIORX) | JP3.3, X8.1 |
| 11 | Net-(MS1-GPIOSCK) | JP3.6, X7.1 |
| 15 | Net-(MS1-GPIOTX) | JP3.2, X2.2 |
| 16 | Net-(MS1-NC) | JP3.1, X2.1 |
| 1 | Net-(MS1-~{RESET}) | JP3.16, X1.2 |
| 18 | SCL | JP1.11, X4.1 |
| 17 | SDA | JP1.12, X4.2 |
| 26 | USB | JP1.3, X10.2 |
| 28 | VBAT | JP1.1, X9.3 |

## JP1 · Feather bus row

SCL/SDA share this row with USB, VBAT, enable and GPIO fanout.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | ENABLE | MS1.27 (EN), S2.3 (O), X10.1 |
| 10 | Net-(MS1-GPIO5) | MS1.19 (GPIO5), X12.3 |
| 9 | Net-(MS1-GPIO6) | MS1.20 (GPIO6), X12.2 |
| 8 | Net-(MS1-GPIO9) | MS1.21 (GPIO9), X12.1 |
| 7 | Net-(MS1-GPIO10) | MS1.22 (GPIO10), X11.3 |
| 6 | Net-(MS1-GPIO11) | MS1.23 (GPIO11), X11.2 |
| 5 | Net-(MS1-GPIO12) | MS1.24 (GPIO12), X11.1 |
| 4 | Net-(MS1-GPIO13) | MS1.25 (GPIO13), X10.3 |
| 11 | SCL | MS1.18 (GPIOSCL), X4.1 |
| 12 | SDA | MS1.17 (GPIOSDA), X4.2 |
| 3 | USB | MS1.26 (USB), X10.2 |
| 1 | VBAT | MS1.28 (VBAT), X9.3 |

## JP3 · Feather signal row

SCK, MOSI, MISO, RX, TX and GPIO contacts pass through from MS1.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3V | MS1.2 (3V), X1.1, X3.1, X3.2 |
| 14 | AREF | MS1.3 (AREF), X5.3 |
| 13 | GND | MS1.4 (GND), S2.2 (P), X5.2, X9.1, X9.2 |
| 12 | Net-(MS1-GPIOA0) | MS1.5 (GPIOA0), X5.1 |
| 11 | Net-(MS1-GPIOA1) | MS1.6 (GPIOA1), X6.3 |
| 10 | Net-(MS1-GPIOA2) | MS1.7 (GPIOA2), X6.2 |
| 9 | Net-(MS1-GPIOA3) | MS1.8 (GPIOA3), X6.1 |
| 8 | Net-(MS1-GPIOA4) | MS1.9 (GPIOA4), X7.3 |
| 7 | Net-(MS1-GPIOA5) | MS1.10 (GPIOA5), X7.2 |
| 4 | Net-(MS1-GPIOMISO) | MS1.13 (GPIOMISO), X8.2 |
| 5 | Net-(MS1-GPIOMOSI) | MS1.12 (GPIOMOSI), X8.3 |
| 3 | Net-(MS1-GPIORX) | MS1.14 (GPIORX), X8.1 |
| 6 | Net-(MS1-GPIOSCK) | MS1.11 (GPIOSCK), X7.1 |
| 2 | Net-(MS1-GPIOTX) | MS1.15 (GPIOTX), X2.2 |
| 1 | Net-(MS1-NC) | MS1.16 (NC), X2.1 |
| 16 | Net-(MS1-~{RESET}) | MS1.1 (~{RESET}), X1.2 |

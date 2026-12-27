# Adafruit DS3231 RTC Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · RTC bus and I/O

SCL and SDA reach IC1. GPIO5 through GPIO13 as fitted, EN and USB go to MS1.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(MS1-EN) | MS1.27 (EN) |
| 9 | Net-(MS1-GPIO5) | MS1.19 (GPIO5) |
| 8 | Net-(MS1-GPIO6) | MS1.20 (GPIO6) |
| 7 | Net-(MS1-GPIO9) | MS1.21 (GPIO9) |
| 6 | Net-(MS1-GPIO10) | MS1.22 (GPIO10) |
| 5 | Net-(MS1-GPIO11) | MS1.23 (GPIO11) |
| 4 | Net-(MS1-GPIO12) | MS1.24 (GPIO12) |
| 3 | Net-(MS1-GPIO13) | MS1.25 (GPIO13) |
| 10 | SCL | IC1.16 (SCL), MS1.18 (GPIOSCL), R2.2 |
| 11 | SDA | IC1.15 (SDA), MS1.17 (GPIOSDA), R1.2 |
| 2 | USB | MS1.26 (USB) |

## JP1 · Feather fanout

MISO, MOSI, SCK, RX, TX and A0 to A5 pass to MS1. Reset also reaches SW1.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3.3V | C1.2, IC1.2 (VCC), MS1.2 (3V), R1.1, R2.1 |
| 13 | GND | B1.-, C1.1, IC1.13 (GND), MS1.4 (GND), SW1.A (P), SW1.A' (P1) |
| 14 | Net-(MS1-AREF) | MS1.3 (AREF) |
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
| 16 | Net-(MS1-~{RESET}) | MS1.1 (~{RESET}), SW1.B (S), SW1.B' (S1) |

## JP3 · Host battery

VBAT connects to MS1 only.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VBAT | MS1.28 (VBAT) |

## JP5 · RTC backup

CR1220 positive connects to B1 and IC1 VBAT.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | CR1220 | B1.+, IC1.14 (VBAT) |

## JP2 · RTC signals

IC1 provides 32KHZ and SQW/INT. Pin 1 reaches its reset pin.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 32KHZ | IC1.1 (32KHZ) |
| 2 | SQW | IC1.3 (SQW/INT) |
| 1 | ~{RTC_RST} | IC1.4 (/RST) |

## MS1 · RTC and fanout

SCL and SDA reach IC1. Serial, SPI and GPIO contacts pass to JP1 and JP4.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.2, IC1.2 (VCC), JP1.15, R1.1, R2.1 |
| 4 | GND | B1.-, C1.1, IC1.13 (GND), JP1.13, SW1.A (P), SW1.A' (P1) |
| 3 | Net-(MS1-AREF) | JP1.14 |
| 27 | Net-(MS1-EN) | JP4.1 |
| 19 | Net-(MS1-GPIO5) | JP4.9 |
| 20 | Net-(MS1-GPIO6) | JP4.8 |
| 21 | Net-(MS1-GPIO9) | JP4.7 |
| 22 | Net-(MS1-GPIO10) | JP4.6 |
| 23 | Net-(MS1-GPIO11) | JP4.5 |
| 24 | Net-(MS1-GPIO12) | JP4.4 |
| 25 | Net-(MS1-GPIO13) | JP4.3 |
| 5 | Net-(MS1-GPIOA0) | JP1.12 |
| 6 | Net-(MS1-GPIOA1) | JP1.11 |
| 7 | Net-(MS1-GPIOA2) | JP1.10 |
| 8 | Net-(MS1-GPIOA3) | JP1.9 |
| 9 | Net-(MS1-GPIOA4) | JP1.8 |
| 10 | Net-(MS1-GPIOA5) | JP1.7 |
| 13 | Net-(MS1-GPIOMISO) | JP1.4 |
| 12 | Net-(MS1-GPIOMOSI) | JP1.5 |
| 14 | Net-(MS1-GPIORX) | JP1.3 |
| 11 | Net-(MS1-GPIOSCK) | JP1.6 |
| 15 | Net-(MS1-GPIOTX) | JP1.2 |
| 16 | Net-(MS1-NC) | JP1.1 |
| 1 | Net-(MS1-~{RESET}) | JP1.16, SW1.B (S), SW1.B' (S1) |
| 18 | SCL | IC1.16 (SCL), JP4.10, R2.2 |
| 17 | SDA | IC1.15 (SDA), JP4.11, R1.2 |
| 26 | USB | JP4.2 |
| 28 | VBAT | JP3.1 |

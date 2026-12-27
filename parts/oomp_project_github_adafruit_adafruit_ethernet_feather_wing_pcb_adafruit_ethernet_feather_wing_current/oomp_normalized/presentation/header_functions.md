# Adafruit Ethernet Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Feather Ethernet controller

MISO_MCU, MOSI and SCK carry Ethernet controller traffic alongside power and ground.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C14.1, C15.1, FB2.1 (P$1), IC1.5 (VCC), JP2.12, R3.2, R5.1, R6.1, R7.1, R8.1, R15.2, U$1.28 (VDD) and 2 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C14.2, C15.2, FB1.1 (P$1), IC1.3 (GND), JP2.10, SJ1.2, SJ2.2, SJ3.2, SW1.A (P), SW1.A' (P1) and 4 more in the pin evidence |
| 13 | MISO_MCU | IC1.4 (Y), JP2.1 |
| 12 | MOSI | JP2.2, U$1.35 (MOSI) |
| 3 | Net-(MS1-AREF) | JP2.11 |
| 27 | Net-(MS1-EN) | JP4.2 |
| 20 | Net-(MS1-GPIO6) | JP4.9 |
| 21 | Net-(MS1-GPIO9) | JP4.8 |
| 22 | Net-(MS1-GPIO10) | JP4.7, SJ4.2 |
| 23 | Net-(MS1-GPIO11) | JP4.6 |
| 24 | Net-(MS1-GPIO12) | JP4.5 |
| 25 | Net-(MS1-GPIO13) | JP4.4 |
| 5 | Net-(MS1-GPIOA0) | JP2.9 |
| 6 | Net-(MS1-GPIOA1) | JP2.8 |
| 7 | Net-(MS1-GPIOA2) | JP2.7 |
| 8 | Net-(MS1-GPIOA3) | JP2.6 |
| 9 | Net-(MS1-GPIOA4) | JP2.5 |
| 10 | Net-(MS1-GPIOA5) | JP2.4 |
| 1 | Net-(MS1-~{RESET}) | JP2.13, SW1.B (S), SW1.B' (S1) |
| 11 | SCK | JP2.3, U$1.33 (SCK) |
| 26 | USB | JP4.3 |
| 28 | VBAT | JP4.1 |
| 19 | unconnected-(MS1-GPIO5-Pad19) | — |
| 14 | unconnected-(MS1-GPIORX-Pad14) | — |
| 18 | unconnected-(MS1-GPIOSCL-Pad18) | — |
| 17 | unconnected-(MS1-GPIOSDA-Pad17) | — |
| 15 | unconnected-(MS1-GPIOTX-Pad15) | — |
| 16 | unconnected-(MS1-NC-Pad16) | — |

## JP2 · SPI and control

MISO_MCU is gated through IC1. SCK and MOSI go to the W5500.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | 3.3V | C14.1, C15.1, FB2.1 (P$1), IC1.5 (VCC), MS1.2 (3V), R3.2, R5.1, R6.1, R7.1, R8.1, R15.2, U$1.28 (VDD) and 2 more in the pin evidence |
| 10 | GND | C1.2, C2.2, C14.2, C15.2, FB1.1 (P$1), IC1.3 (GND), MS1.4 (GND), SJ1.2, SJ2.2, SJ3.2, SW1.A (P), SW1.A' (P1) and 4 more in the pin evidence |
| 1 | MISO_MCU | IC1.4 (Y), MS1.13 (GPIOMISO) |
| 2 | MOSI | MS1.12 (GPIOMOSI), U$1.35 (MOSI) |
| 11 | Net-(MS1-AREF) | MS1.3 (AREF) |
| 9 | Net-(MS1-GPIOA0) | MS1.5 (GPIOA0) |
| 8 | Net-(MS1-GPIOA1) | MS1.6 (GPIOA1) |
| 7 | Net-(MS1-GPIOA2) | MS1.7 (GPIOA2) |
| 6 | Net-(MS1-GPIOA3) | MS1.8 (GPIOA3) |
| 5 | Net-(MS1-GPIOA4) | MS1.9 (GPIOA4) |
| 4 | Net-(MS1-GPIOA5) | MS1.10 (GPIOA5) |
| 13 | Net-(MS1-~{RESET}) | MS1.1 (~{RESET}), SW1.B (S), SW1.B' (S1) |
| 3 | SCK | MS1.11 (GPIOSCK), U$1.33 (SCK) |

## JP1 · Ethernet control

CS, IRQ and RESET reach the W5500. SJ4 can connect CS to the host.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | CS | IC1.1 (~{OE}), R15.1, SJ4.1, U$1.32 (SCSN) |
| 2 | IRQ | R3.1, U$1.36 (INTN) |
| 3 | RESET | R8.2, U$1.37 (RSTN) |

## JP4 · Feather supply

VBAT and USB reach MS1 on separate nets.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | Net-(MS1-EN) | MS1.27 (EN) |
| 9 | Net-(MS1-GPIO6) | MS1.20 (GPIO6) |
| 8 | Net-(MS1-GPIO9) | MS1.21 (GPIO9) |
| 7 | Net-(MS1-GPIO10) | MS1.22 (GPIO10), SJ4.2 |
| 6 | Net-(MS1-GPIO11) | MS1.23 (GPIO11) |
| 5 | Net-(MS1-GPIO12) | MS1.24 (GPIO12) |
| 4 | Net-(MS1-GPIO13) | MS1.25 (GPIO13) |
| 3 | USB | MS1.26 (USB) |
| 1 | VBAT | MS1.28 (VBAT) |

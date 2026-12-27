# Adafruit Latching Relay Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · Feather bus

SCL, SDA and GPIO contacts share MS1 alongside EN and USB.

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
| 10 | Net-(MS1-GPIOSCL) | MS1.18 (GPIOSCL) |
| 11 | Net-(MS1-GPIOSDA) | MS1.17 (GPIOSDA) |
| 2 | Net-(MS1-USB) | MS1.26 (USB) |

## JP1 · Feather I/O

SPI, RX, TX and analog contacts pass directly to MS1 along with reset and power.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3.3V | C1.1, D1.C, D3.C, MS1.2 (3V), R3.2, R6.2, X3.1, X3.6 (1) |
| 13 | GND | C1.2, MS1.4 (GND), Q1.2 (E), Q2.2 (E), R2.1, R5.1, SW1.A (P), SW1.A' (P1) |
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
| 16 | RESET | MS1.1 (~{RESET}), SW1.B (S), SW1.B' (S1) |

## SET0 · Set input

R1 feeds Q1 base from this contact. R2 returns it to GND.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(R1-Pad1) | R1.1 |

## UNSET0 · Unset input

R4 feeds Q2 base from this contact. R5 returns it to GND.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(R4-Pad1) | R4.1 |

## VBAT0 · Battery tap

VBAT passes directly to MS1.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VBAT | MS1.28 (VBAT) |

## MS1 · Feather host

Power feeds relay and SW1 reaches reset. Bus pins pass through JP1 and JP4.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, D1.C, D3.C, JP1.15, R3.2, R6.2, X3.1, X3.6 (1) |
| 4 | GND | C1.2, JP1.13, Q1.2 (E), Q2.2 (E), R2.1, R5.1, SW1.A (P), SW1.A' (P1) |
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
| 18 | Net-(MS1-GPIOSCL) | JP4.10 |
| 17 | Net-(MS1-GPIOSDA) | JP4.11 |
| 15 | Net-(MS1-GPIOTX) | JP1.2 |
| 16 | Net-(MS1-NC) | JP1.1 |
| 26 | Net-(MS1-USB) | JP4.2 |
| 1 | RESET | JP1.16, SW1.B (S), SW1.B' (S1) |
| 28 | VBAT | VBAT0.1 |

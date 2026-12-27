# Adafruit OLED Feather Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Feather OLED control

SCL and SDA serve the OLED. H, I and J carry switch signals alongside reset.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C4.2, IC5.3 (VCC), JP1.15, LCD1.5 (VBAT), LCD1.8 (VDD), R1.2, R2.2, R4.2, R7.2 |
| 4 | GND | C4.1, C5.1, C6.1, IC5.1 (GND), JP1.13, LCD1.7 (VSS), R3.1, SW1.A (P), SW1.A' (P1), SW2.A (P), SW2.A' (P1), SW3.A (P) and 3 more in the pin evidence |
| 19 | H | JP2.10, SW3.B (S), SW3.B' (S1) |
| 20 | I | JP2.9, R1.1, SW4.B (S), SW4.B' (S1) |
| 21 | J | JP2.8, SW2.B (S), SW2.B' (S1) |
| 3 | Net-(MS1-AREF) | JP1.14 |
| 27 | Net-(MS1-EN) | JP2.2 |
| 22 | Net-(MS1-GPIO10) | JP2.7 |
| 23 | Net-(MS1-GPIO11) | JP2.6 |
| 24 | Net-(MS1-GPIO12) | JP2.5 |
| 25 | Net-(MS1-GPIO13) | JP2.4 |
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
| 26 | Net-(MS1-USB) | JP2.3 |
| 28 | Net-(MS1-VBAT) | JP2.1 |
| 18 | SCL | JP2.11, LCD1.10 (SCL), R7.1 |
| 17 | SDA | JP2.12, LCD1.11 (SDA), R4.1 |
| 1 | ~{RESET} | JP1.16, SJ1.1, SW1.B (S), SW1.B' (S1) |

## JP2 · OLED and buttons

SCL/SDA reach LCD1. H, I and J reach buttons and Feather GPIO.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | H | MS1.19 (GPIO5), SW3.B (S), SW3.B' (S1) |
| 9 | I | MS1.20 (GPIO6), R1.1, SW4.B (S), SW4.B' (S1) |
| 8 | J | MS1.21 (GPIO9), SW2.B (S), SW2.B' (S1) |
| 2 | Net-(MS1-EN) | MS1.27 (EN) |
| 7 | Net-(MS1-GPIO10) | MS1.22 (GPIO10) |
| 6 | Net-(MS1-GPIO11) | MS1.23 (GPIO11) |
| 5 | Net-(MS1-GPIO12) | MS1.24 (GPIO12) |
| 4 | Net-(MS1-GPIO13) | MS1.25 (GPIO13) |
| 3 | Net-(MS1-USB) | MS1.26 (USB) |
| 1 | Net-(MS1-VBAT) | MS1.28 (VBAT) |
| 11 | SCL | LCD1.10 (SCL), MS1.18 (GPIOSCL), R7.1 |
| 12 | SDA | LCD1.11 (SDA), MS1.17 (GPIOSDA), R4.1 |

## JP1 · Feather signal row

Host SCK, MOSI, MISO, RX, TX and A0–A5 pass to JP1. The OLED uses the opposite row.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3.3V | C4.2, IC5.3 (VCC), LCD1.5 (VBAT), LCD1.8 (VDD), MS1.2 (3V), R1.2, R2.2, R4.2, R7.2 |
| 13 | GND | C4.1, C5.1, C6.1, IC5.1 (GND), LCD1.7 (VSS), MS1.4 (GND), R3.1, SW1.A (P), SW1.A' (P1), SW2.A (P), SW2.A' (P1), SW3.A (P) and 3 more in the pin evidence |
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
| 16 | ~{RESET} | MS1.1 (~{RESET}), SJ1.1, SW1.B (S), SW1.B' (S1) |

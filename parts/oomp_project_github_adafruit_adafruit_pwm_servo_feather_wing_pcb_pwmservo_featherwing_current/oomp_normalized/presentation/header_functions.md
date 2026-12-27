# PWMServo Featherwing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## MS1 · Feather servo interface

SCL and SDA control PWM alongside VCC, USB supply, VBAT and ground.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/feather`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.2, C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, JP3.13 and 13 more in the pin evidence |
| 3 | Net-(MS1-AREF) | JP3.14 |
| 27 | Net-(MS1-EN) | JP4.2 |
| 19 | Net-(MS1-GPIO5) | JP4.10 |
| 20 | Net-(MS1-GPIO6) | JP4.9 |
| 21 | Net-(MS1-GPIO9) | JP4.8 |
| 22 | Net-(MS1-GPIO10) | JP4.7 |
| 23 | Net-(MS1-GPIO11) | JP4.6 |
| 24 | Net-(MS1-GPIO12) | JP4.5 |
| 25 | Net-(MS1-GPIO13) | JP4.4 |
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
| 15 | Net-(MS1-GPIOTX) | JP3.2 |
| 16 | Net-(MS1-NC) | JP3.1 |
| 1 | Net-(MS1-~{RESET}) | JP3.16, SW1.B (S), SW1.B' (S1) |
| 18 | SCL | JP4.11, R2.4 (1), U1.26 (SCL) |
| 17 | SDA | JP4.12, R2.3 (1), U1.27 (SDA) |
| 26 | USB | JP4.3 |
| 28 | VBAT | JP4.1 |
| 2 | VCC | C1.1, JP3.15, R2.5 (2), R2.6 (2), SJ_A0.1, SJ_A1.1, SJ_A2.1, SJ_A3.1, SJ_A4.1, SJ_A5.1, U1.28 (VDD) |

## JP4 · I²C and supply

SCL/SDA reach U1. VBAT and USB are separate from the servo supply.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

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
| 11 | SCL | MS1.18 (GPIOSCL), R2.4 (1), U1.26 (SCL) |
| 12 | SDA | MS1.17 (GPIOSDA), R2.3 (1), U1.27 (SDA) |
| 3 | USB | MS1.26 (USB) |
| 1 | VBAT | MS1.28 (VBAT) |

## JP3 · Feather signal row

SCK, MOSI, MISO, RX, TX and GPIO contacts pass through from MS1.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 13 | GND | C1.2, C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP2.12, JP2.3, JP2.6, JP2.9, MS1.4 (GND) and 13 more in the pin evidence |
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
| 15 | VCC | C1.1, MS1.2 (3V), R2.5 (2), R2.6 (2), SJ_A0.1, SJ_A1.1, SJ_A2.1, SJ_A3.1, SJ_A4.1, SJ_A5.1, U1.28 (VDD) |

## JP1 · PWM outputs

PWM4–7 reach this row through individual series elements alongside 5.0V and ground.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | 5.0V | C2.+, JP2.11, JP2.2, JP2.5, JP2.8, LED1.A, Q1.1 (S), Q1.2 (S), Q1.3 (S) |
| 2 | 5.0V | C2.+, JP2.11, JP2.2, JP2.5, JP2.8, LED1.A, Q1.1 (S), Q1.2 (S), Q1.3 (S) |
| 5 | 5.0V | C2.+, JP2.11, JP2.2, JP2.5, JP2.8, LED1.A, Q1.1 (S), Q1.2 (S), Q1.3 (S) |
| 8 | 5.0V | C2.+, JP2.11, JP2.2, JP2.5, JP2.8, LED1.A, Q1.1 (S), Q1.2 (S), Q1.3 (S) |
| 12 | GND | C1.2, C2.-, J1.2, JP2.12, JP2.3, JP2.6, JP2.9, JP3.13, MS1.4 (GND), Q1.4 (G), R1.1, R1.2 (1) and 10 more in the pin evidence |
| 3 | GND | C1.2, C2.-, J1.2, JP2.12, JP2.3, JP2.6, JP2.9, JP3.13, MS1.4 (GND), Q1.4 (G), R1.1, R1.2 (1) and 10 more in the pin evidence |
| 6 | GND | C1.2, C2.-, J1.2, JP2.12, JP2.3, JP2.6, JP2.9, JP3.13, MS1.4 (GND), Q1.4 (G), R1.1, R1.2 (1) and 10 more in the pin evidence |
| 9 | GND | C1.2, C2.-, J1.2, JP2.12, JP2.3, JP2.6, JP2.9, JP3.13, MS1.4 (GND), Q1.4 (G), R1.1, R1.2 (1) and 10 more in the pin evidence |
| 1 | Net-(R11A-2) | R11.8 (2) |
| 4 | Net-(R11B-2) | R11.7 (2) |
| 7 | Net-(R11C-2) | R11.6 (2) |
| 10 | Net-(R11D-2) | R11.5 (2) |

## JP2 · PWM outputs

PWM0–3 reach this row through individual series elements alongside 5.0V and ground.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | 5.0V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, LED1.A, Q1.1 (S), Q1.2 (S), Q1.3 (S) |
| 2 | 5.0V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, LED1.A, Q1.1 (S), Q1.2 (S), Q1.3 (S) |
| 5 | 5.0V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, LED1.A, Q1.1 (S), Q1.2 (S), Q1.3 (S) |
| 8 | 5.0V | C2.+, JP1.11, JP1.2, JP1.5, JP1.8, LED1.A, Q1.1 (S), Q1.2 (S), Q1.3 (S) |
| 12 | GND | C1.2, C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP3.13, MS1.4 (GND), Q1.4 (G), R1.1, R1.2 (1) and 10 more in the pin evidence |
| 3 | GND | C1.2, C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP3.13, MS1.4 (GND), Q1.4 (G), R1.1, R1.2 (1) and 10 more in the pin evidence |
| 6 | GND | C1.2, C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP3.13, MS1.4 (GND), Q1.4 (G), R1.1, R1.2 (1) and 10 more in the pin evidence |
| 9 | GND | C1.2, C2.-, J1.2, JP1.12, JP1.3, JP1.6, JP1.9, JP3.13, MS1.4 (GND), Q1.4 (G), R1.1, R1.2 (1) and 10 more in the pin evidence |
| 1 | Net-(R13A-2) | R13.8 (2) |
| 4 | Net-(R13B-2) | R13.7 (2) |
| 7 | Net-(R13C-2) | R13.6 (2) |
| 10 | Net-(R13D-2) | R13.5 (2) |

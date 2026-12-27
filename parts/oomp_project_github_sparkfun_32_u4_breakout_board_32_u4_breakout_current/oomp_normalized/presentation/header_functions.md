# 32 U4 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Digital I/O

Connect external digital inputs or outputs · Exposes PB0, PB4, PB5, PB6, PB7, PE6 · connects to U1 ATMEGA32U4

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | PB0 | U1.8 (PB0(SS)) |
| 2 | PB4 | U1.28 (PB4(ADC11)) |
| 3 | PB5 | U1.29 (PB5(ADC12)) |
| 4 | PB6 | U1.30 (PB6(ADC13)) |
| 5 | PB7 | U1.12 (PB7) |
| 6 | PE6 | U1.1 (PE6) |

## JP1 · I²C access + UART serial

Exposes 3.3V, 5V, GND, PD4, PD5, PD6, PD7 and more · connects to U1 ATMEGA32U4

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C5.1, JP2.2, SJ1.1, U2.5 (OUT) |
| 3 | 5V | C8.A (+), F1.2, JP2.3, R4.2, SJ1.3, U1.2 (UVCC), U1.7 (VBUS), U2.1 (IN), U2.3 (EN) |
| 4 | GND | C1.2, C2.1, C3.1, C4.2, C5.2, C6.2, C7.2, C8.C (-), C9.2, J1.6, JP2.4, LED1.C and 9 more in the pin evidence |
| 9 | PD4 | U1.25 (PD4(ADC8)) |
| 10 | PD5 | U1.22 (PD5) |
| 11 | PD6 | U1.26 (PD6(ADC9)) |
| 12 | PD7 | U1.27 (PD7(ADC10)) |
| 7 | RX | U1.20 (PD2(RX)) |
| 5 | SCL | U1.18 (PD0(SCL)) |
| 6 | SDA | U1.19 (PD1(SDA)) |
| 8 | TX | U1.21 (PD3(TX)) |
| 1 | VCC | C6.1, C7.1, C9.1, J1.2, JP2.1, R1.2, SJ1.2, U1.14 (VCC), U1.24 (AVCC), U1.34 (VCC), U1.44 (AVCC) |

## JP2 · Digital I/O

Connect external digital inputs or outputs · Exposes 3.3V, 5V, GND, PC6, PC7, PF0, PF1 and more · connects to U1 ATMEGA32U4

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C5.1, JP1.2, SJ1.1, U2.5 (OUT) |
| 3 | 5V | C8.A (+), F1.2, JP1.3, R4.2, SJ1.3, U1.2 (UVCC), U1.7 (VBUS), U2.1 (IN), U2.3 (EN) |
| 4 | GND | C1.2, C2.1, C3.1, C4.2, C5.2, C6.2, C7.2, C8.C (-), C9.2, J1.6, JP1.4, LED1.C and 9 more in the pin evidence |
| 11 | PC6 | U1.31 (PC6) |
| 12 | PC7 | U1.32 (PC7) |
| 5 | PF0 | U1.41 (PF0(ADC0)) |
| 6 | PF1 | U1.40 (PF1(ADC1)) |
| 7 | PF4 | U1.39 (PF4(ADC4)) |
| 8 | PF5 | U1.38 (PF5(ADC5)) |
| 9 | PF6 | U1.37 (PF6(ADC6)) |
| 10 | PF7 | U1.36 (PF7(ADC7)) |
| 1 | VCC | C6.1, C7.1, C9.1, J1.2, JP1.1, R1.2, SJ1.2, U1.14 (VCC), U1.24 (AVCC), U1.34 (VCC), U1.44 (AVCC) |

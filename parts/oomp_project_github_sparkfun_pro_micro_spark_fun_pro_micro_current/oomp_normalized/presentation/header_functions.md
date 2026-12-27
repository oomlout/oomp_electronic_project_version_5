# Spark Fun Pro Micro · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP6 · SPI access

Access the synchronous serial bus · Exposes A0, A1, A2, A3, D10, GND, MISO and more · connects to U3 ATMEGA32U4 / R2 10K

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | A0 | U3.36 (PF7(ADC7)) |
| 7 | A1 | U3.37 (PF6(ADC6)) |
| 6 | A2 | U3.38 (PF5(ADC5)) |
| 5 | A3 | U3.39 (PF4(ADC4)) |
| 12 | D10 | U3.30 (PB6(ADC13)) |
| 2 | GND | C1.1, C2.2, C3.1, C4.2, C5.1, C6.1, C10.2, C13.C (-), C19.C (-), JP7.10, JP7.9, LED1.C and 8 more in the pin evidence |
| 10 | MISO | U3.11 (PB0(SS)) |
| 11 | MOSI | U3.10 (PB2(MOSI)) |
| 1 | RAW | C19.A (+), D2.1 (C), U2.1 (IN), U2.3 (EN) |
| 3 | RESET | R2.1, U3.13 (~{RESET}) |
| 9 | SCK | U3.9 (PB1(SCK)) |
| 4 | VCC | C3.2, C10.1, C13.A (+), D1.A, D3.A, R2.2, R11.2, SJ1.2, U2.5 (OUT), U3.14 (VCC), U3.24 (AVCC), U3.34 (VCC) and 1 more in the pin evidence |

## JP7 · UART serial

Connect serial transmit and receive lines · Exposes D2, D3, D4, D5, D6, D7, D8 and more · connects to U3 ATMEGA32U4

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | D2 | U3.19 (PD1(SDA)) |
| 7 | D3 | U3.18 (PD0(SCL)) |
| 6 | D4 | U3.25 (PD4(ADC8)) |
| 5 | D5 | U3.31 (PC6) |
| 4 | D6 | U3.27 (PD7(ADC10)) |
| 3 | D7 | U3.1 (PE6) |
| 2 | D8 | U3.28 (PB4(ADC11)) |
| 1 | D9 | U3.29 (PB5(ADC12)) |
| 10 | GND | C1.1, C2.2, C3.1, C4.2, C5.1, C6.1, C10.2, C13.C (-), C19.C (-), JP6.2, LED1.C, U2.2 (GND) and 7 more in the pin evidence |
| 9 | GND | C1.1, C2.2, C3.1, C4.2, C5.1, C6.1, C10.2, C13.C (-), C19.C (-), JP6.2, LED1.C, U2.2 (GND) and 7 more in the pin evidence |
| 11 | RXI | U3.20 (PD2(RX)) |
| 12 | TXO | U3.21 (PD3(TX)) |

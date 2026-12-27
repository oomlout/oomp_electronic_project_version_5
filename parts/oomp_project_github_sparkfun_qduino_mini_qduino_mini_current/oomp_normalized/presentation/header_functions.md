# Qduino Mini · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Analog and digital I/O

A0 through A5 and D6, D8, D9 and D12 accompany VCC and ground.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | A0 | U1.36 (PF7(ADC7)) |
| 8 | A1 | U1.37 (PF6(ADC6)) |
| 9 | A2 | U1.38 (PF5(ADC5)) |
| 10 | A3 | U1.39 (PF4(ADC4)) |
| 11 | A4 | U1.40 (PF1(ADC1)) |
| 12 | A5 | U1.41 (PF0(ADC0)) |
| 3 | D6 | U1.27 (PD7(ADC10)) |
| 4 | D8 | U1.28 (PB4(ADC11)) |
| 5 | D9 | U1.29 (PB5(ADC12)) |
| 6 | D12 | U1.26 (PD6(ADC9)) |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, J1.1 (-), JP2.GND1 (GND), JP2.SHIELD1 (SHIELD), JP2.SHIELD2 (SHIELD), JP2.SHIELD3 (SHIELD) and 18 more in the pin evidence |
| 1 | VCC | C7.1, D2.4 (ANODE), D3.4 (ANODE), D4.A, R8.2, R11.2, R12.2, U1.14 (VCC), U1.24 (AVCC), U1.34 (VCC), U1.44 (AVCC), U4.5 (VCC) |

## JP4 · I2C, SPI, UART and GPIO

Access SDA/SCL, MOSI/MISO/SCK, RX/TX and D4/D5 beside reset, battery and USB supplies.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | D4 | U1.25 (PD4(ADC8)) |
| 6 | D5 | U1.31 (PC6) |
| 7 | LIPO | C2.1, J1.2 (+), Q1.3 (D), U2.3 (VBAT), U3.P$2 (CELL), U3.P$3 (VDD) |
| 10 | MISO | U1.11 (PB3(MISO)) |
| 11 | MOSI | U1.10 (PB2(MOSI)) |
| 1 | RX | U1.20 (PD2(RX)) |
| 12 | SCK | U1.9 (PB1(SCK)) |
| 4 | SCL | R12.1, U1.18 (PD0(SCL)), U3.P$7 (SCL) |
| 3 | SDA | R11.1, U1.19 (PD1(SDA)), U3.P$8 (SDA) |
| 2 | TX | U1.21 (PD3(TX)) |
| 8 | VBUS | C1.1, C3.1, D1.A, JP2.VBUS1 (VCC), Q1.1 (G), R6.2, U1.2 (UVCC), U1.7 (VBUS), U2.4 (VIN) |
| 9 | ~{RST} | R8.1, U1.13 (~{RESET}) |

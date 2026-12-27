# makey makey · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP12 · Input contacts

A0 to A5 reach U1. Check high resistance branches and electrode conditions.

[Highlight B49](functional_blocks.html#B49) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | R4.1, U1.36 (PF7(ADC7)) |
| 1-2 | A0 | R4.1, U1.36 (PF7(ADC7)) |
| 2 | A1 | R5.1, U1.37 (PF6(ADC6)) |
| 2-2 | A1 | R5.1, U1.37 (PF6(ADC6)) |
| 3 | A2 | R6.1, U1.38 (PF5(ADC5)) |
| 3-2 | A2 | R6.1, U1.38 (PF5(ADC5)) |
| 4 | A3 | R7.1, U1.39 (PF4(ADC4)) |
| 4-2 | A3 | R7.1, U1.39 (PF4(ADC4)) |
| 5 | A4 | R8.1, U1.40 (PF1(ADC1)) |
| 5-2 | A4 | R8.1, U1.40 (PF1(ADC1)) |
| 6 | A5 | R9.1, U1.41 (PF0(ADC0)) |
| 6-2 | A5 | R9.1, U1.41 (PF0(ADC0)) |

## JP13 · Input contacts

D0 to D5 reach U1. Check shared high resistance bias paths.

[Highlight B50](functional_blocks.html#B50) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | D0 | R10.1, U1.20 (PD2(RX)) |
| 6-2 | D0 | R10.1, U1.20 (PD2(RX)) |
| 5 | D1 | R11.1, U1.21 (PD3(TX)) |
| 5-2 | D1 | R11.1, U1.21 (PD3(TX)) |
| 4 | D2 | R12.1, U1.19 (PD1(SDA)) |
| 4-2 | D2 | R12.1, U1.19 (PD1(SDA)) |
| 3 | D3 | R13.1, U1.18 (PD0(SCL)) |
| 3-2 | D3 | R13.1, U1.18 (PD0(SCL)) |
| 2 | D4 | R14.1, U1.25 (PD4(ADC8)) |
| 2-2 | D4 | R14.1, U1.25 (PD4(ADC8)) |
| 1 | D5 | R15.1, U1.31 (PC6) |
| 1-2 | D5 | R15.1, U1.31 (PC6) |

## JP14 · Auxiliary row

D14 to D16, RESET, VCC and GND. Check pin order before programming.

[Highlight B51](functional_blocks.html#B51) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | D14 | U1.11 (PB3(MISO)) |
| 6-2 | D14 | U1.11 (PB3(MISO)) |
| 1 | D15 | R27.1, RIGHT0.1@0 (1), RIGHT0.1@2 (1), U1.9 (PB1(SCK)) |
| 1-2 | D15 | R27.1, RIGHT0.1@0 (1), RIGHT0.1@2 (1), U1.9 (PB1(SCK)) |
| 5 | D16 | U1.10 (PB2(MOSI)) |
| 5-2 | D16 | U1.10 (PB2(MOSI)) |
| 3 | GND | C1.1, C2.1, C3.2, C4.2, C5.1, C6.1, C7.C (-), C8.1, JP3.1, JP3.1-2 (1), JP3.2, JP3.2-2 (2) and 28 more in the pin evidence |
| 3-2 | GND | C1.1, C2.1, C3.2, C4.2, C5.1, C6.1, C7.C (-), C8.1, JP3.1, JP3.1-2 (1), JP3.2, JP3.2-2 (2) and 28 more in the pin evidence |
| 2 | RESET | R3.1, U1.13 (~{RESET}) |
| 2-2 | RESET | R3.1, U1.13 (~{RESET}) |
| 4 | VCC | C5.2, C6.2, C7.A (+), C8.2, F1.2, LED7.A, R3.2, R16.2, R17.2, R18.2, R19.2, R24.2 and 12 more in the pin evidence |
| 4-2 | VCC | C5.2, C6.2, C7.A (+), C8.2, F1.2, LED7.A, R3.2, R16.2, R17.2, R18.2, R19.2, R24.2 and 12 more in the pin evidence |

## JP3 · Earth contacts

All six pads share GND with the clip returns.

[Highlight B52](functional_blocks.html#B52) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.1, C2.1, C3.2, C4.2, C5.1, C6.1, C7.C (-), C8.1, JP5.1@0 (1), JP5.1@2 (1), JP6.1@0 (1), JP6.1@2 (1) and 18 more in the pin evidence |
| 1-2 | GND | C1.1, C2.1, C3.2, C4.2, C5.1, C6.1, C7.C (-), C8.1, JP5.1@0 (1), JP5.1@2 (1), JP6.1@0 (1), JP6.1@2 (1) and 18 more in the pin evidence |
| 2 | GND | C1.1, C2.1, C3.2, C4.2, C5.1, C6.1, C7.C (-), C8.1, JP5.1@0 (1), JP5.1@2 (1), JP6.1@0 (1), JP6.1@2 (1) and 18 more in the pin evidence |
| 2-2 | GND | C1.1, C2.1, C3.2, C4.2, C5.1, C6.1, C7.C (-), C8.1, JP5.1@0 (1), JP5.1@2 (1), JP6.1@0 (1), JP6.1@2 (1) and 18 more in the pin evidence |
| 3 | GND | C1.1, C2.1, C3.2, C4.2, C5.1, C6.1, C7.C (-), C8.1, JP5.1@0 (1), JP5.1@2 (1), JP6.1@0 (1), JP6.1@2 (1) and 18 more in the pin evidence |
| 3-2 | GND | C1.1, C2.1, C3.2, C4.2, C5.1, C6.1, C7.C (-), C8.1, JP5.1@0 (1), JP5.1@2 (1), JP6.1@0 (1), JP6.1@2 (1) and 18 more in the pin evidence |
| 4 | GND | C1.1, C2.1, C3.2, C4.2, C5.1, C6.1, C7.C (-), C8.1, JP5.1@0 (1), JP5.1@2 (1), JP6.1@0 (1), JP6.1@2 (1) and 18 more in the pin evidence |
| 4-2 | GND | C1.1, C2.1, C3.2, C4.2, C5.1, C6.1, C7.C (-), C8.1, JP5.1@0 (1), JP5.1@2 (1), JP6.1@0 (1), JP6.1@2 (1) and 18 more in the pin evidence |
| 5 | GND | C1.1, C2.1, C3.2, C4.2, C5.1, C6.1, C7.C (-), C8.1, JP5.1@0 (1), JP5.1@2 (1), JP6.1@0 (1), JP6.1@2 (1) and 18 more in the pin evidence |
| 5-2 | GND | C1.1, C2.1, C3.2, C4.2, C5.1, C6.1, C7.C (-), C8.1, JP5.1@0 (1), JP5.1@2 (1), JP6.1@0 (1), JP6.1@2 (1) and 18 more in the pin evidence |
| 6 | GND | C1.1, C2.1, C3.2, C4.2, C5.1, C6.1, C7.C (-), C8.1, JP5.1@0 (1), JP5.1@2 (1), JP6.1@0 (1), JP6.1@2 (1) and 18 more in the pin evidence |
| 6-2 | GND | C1.1, C2.1, C3.2, C4.2, C5.1, C6.1, C7.C (-), C8.1, JP5.1@0 (1), JP5.1@2 (1), JP6.1@0 (1), JP6.1@2 (1) and 18 more in the pin evidence |

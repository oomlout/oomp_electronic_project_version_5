# Spark Fun Badger Stick · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP5 · Additional analog inputs

A6 and A7 extend the A0 to A5 row on JP3.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A6 | U2.19 (ADC6) |
| 2 | A7 | U2.22 (ADC7) |

## JP6 · UART serial

Connect serial transmit and receive lines · Exposes GND, RXI, TXO · connects to U2 ATMEGA328P_TQFP

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.C (-), C2.C (-), C3.2, C5.2, C6.2, C7.2, C8.2, D3.C, J1.1 (-), JP1.GND, JP2.9, JP3.2 and 15 more in the pin evidence |
| 1 | RXI | JP2.11, R5.2, U2.30 (PD0(RXD)) |
| 3 | TXO | JP2.12, R6.2, U2.31 (PD1(TXD)) |

## JP3 · SPI access

Access the synchronous serial bus · Exposes A0, A1, A2, A3, A4, A5, D10 and more · connects to U2 ATMEGA328P_TQFP

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | A0 | U2.23 (PC0(ADC0)) |
| 7 | A1 | U2.24 (PC1(ADC1)) |
| 6 | A2 | U2.25 (PC2(ADC2)) |
| 5 | A3 | U2.26 (PC3(ADC3)) |
| 4 | A4 | U2.27 (PC4(ADC4/SDA)) |
| 3 | A5 | U2.28 (PC5(ADC5/SCL)) |
| 12 | D10 | U2.14 (PB2(SS/OC1B)) |
| 2 | GND | C1.C (-), C2.C (-), C3.2, C5.2, C6.2, C7.2, C8.2, D3.C, J1.1 (-), JP1.GND, JP2.9, JP6.2 and 15 more in the pin evidence |
| 10 | MISO | U2.16 (PB4(MISO)) |
| 11 | MOSI | U2.15 (PB3(MOSI/OC2)) |
| 9 | SCK | R4.2, U2.17 (PB5(SCK)) |
| 1 | VCC | C6.1, D1.C, Q1.2 (S), R3.2, U2.18 (AVCC), U2.4 (VCC), U2.6 (VCC) |

## JP2 · UART serial

Connect serial transmit and receive lines · Exposes 3.3V, 5V, D2, D3, D4, D5, D6 and more · connects to U2 ATMEGA328P_TQFP / C4 0.1uF

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 14 | 3.3V | C2.A (+), C3.1, D1.A, D2.A, Q1.1 (G), R1.2, U1.5 (OUT), U3.4 (VCCIO) |
| 15 | 5V | C1.A (+), C7.1, JP1.5V (VBUS), U1.1 (IN), U1.3 (EN), U3.20 (VCC) |
| 8 | D2 | U2.32 (PD2(INT0)) |
| 7 | D3 | U2.1 (PD3(INT1)) |
| 6 | D4 | U2.2 (PD4(XCK/T0)) |
| 5 | D5 | U2.9 (PD5(T1)) |
| 4 | D6 | U2.10 (PD6(AIN0)) |
| 3 | D7 | U2.11 (PD7(AIN1)) |
| 2 | D8 | U2.12 (PB0(ICP)) |
| 1 | D9 | U2.13 (PB1(OC1A)) |
| 13 | DTR | C4.1, U3.2 (DTR) |
| 9 | GND | C1.C (-), C2.C (-), C3.2, C5.2, C6.2, C7.2, C8.2, D3.C, J1.1 (-), JP1.GND, JP3.2, JP6.2 and 15 more in the pin evidence |
| 10 | RESET | C4.2, R3.1, S1.3 (2), S1.4 (2), U2.29 (PC6(/RESET)) |
| 11 | RXI | JP6.1, R5.2, U2.30 (PD0(RXD)) |
| 12 | TXO | JP6.3, R6.2, U2.31 (PD1(TXD)) |

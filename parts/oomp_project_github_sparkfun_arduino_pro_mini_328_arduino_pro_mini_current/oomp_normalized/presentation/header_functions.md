# SparkFun Arduino Pro Mini 328 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP6 · SPI and analog pins

SCK, MISO and MOSI share this row with A0 through A3, RESET, D10 and the power rails.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header/breakout`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | A0 | U1.23 (PC0(ADC0)) |
| 7 | A1 | U1.24 (PC1(ADC1)) |
| 6 | A2 | U1.25 (PC2(ADC2)) |
| 5 | A3 | U1.26 (PC3(ADC3)) |
| 12 | D10 | U1.14 (PB2(SS/OC1B)) |
| 2 | GND | C1.1, C3.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP7.9, Q1.2, R11.1, S1.1 and 5 more in the pin evidence |
| 10 | MISO | U1.16 (PB4(MISO)) |
| 11 | MOSI | U1.15 (PB3(MOSI/OC2)) |
| 1 | RAW | C19.A (+), U2.1 (IN), U2.3 (EN) |
| 3 | RESET | C2.1, JP7.10, R2.1, S1.3 (2), S1.4 (2), U1.29 (PC6(/RESET)) |
| 9 | SCK | R6.1, U1.17 (PB5(SCK)) |
| 4 | VCC | C3.2, C10.1, C13.A (+), JP1.4 (VCC), R1.2, R2.2, R3.2, SJ1.2, U1.18 (AVCC), U1.4 (VCC), U1.6 (VCC) |

## JP7 · UART and digital pins

RXI and TXO carry serial data alongside D2 through D9, RESET and GND.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header/breakout`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | D2 | U1.32 (PD2(INT0)) |
| 7 | D3 | U1.1 (PD3(INT1)) |
| 6 | D4 | U1.2 (PD4(XCK/T0)) |
| 5 | D5 | U1.9 (PD5(T1)) |
| 4 | D6 | U1.10 (PD6(AIN0)) |
| 3 | D7 | U1.11 (PD7(AIN1)) |
| 2 | D8 | U1.12 (PB0(ICP)) |
| 1 | D9 | U1.13 (PB1(OC1A)) |
| 9 | GND | C1.1, C3.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP6.2, Q1.2, R11.1, S1.1 and 5 more in the pin evidence |
| 10 | RESET | C2.1, JP6.3, R2.1, S1.3 (2), S1.4 (2), U1.29 (PC6(/RESET)) |
| 11 | RXI | JP1.3 (TXO), U1.30 (PD0(RXD)) |
| 12 | TXO | JP1.2 (RXI), U1.31 (PD1(TXD)) |

## JP2 · Analog pins A4 and A5

A4 and A5 bring out the Pro Mini analog pin pair.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header/breakout`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A4 | R1.1, U1.27 (PC4(ADC4/SDA)) |
| 2 | A5 | R3.1, U1.28 (PC5(ADC5/SCL)) |

## JP3 · Analog pins A6 and A7

A6 and A7 bring out two more Pro Mini analog pins.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header/breakout`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A6 | U1.19 (ADC6) |
| 2 | A7 | U1.22 (ADC7) |

## JP1 · UART serial

Connect serial transmit and receive lines · Exposes DTR, GND, RXI, TXO, VCC · connects to U1 ATMEGA328 / C2 0.1uF

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header/uart_six`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DTR | C2.2 |
| 5 | GND | C1.1, C3.1, C10.2, C13.C (-), C19.C (-), D3.C, JP6.2, JP7.9, Q1.2, R11.1, S1.1, S1.2 (1) and 4 more in the pin evidence |
| 6 | GND | C1.1, C3.1, C10.2, C13.C (-), C19.C (-), D3.C, JP6.2, JP7.9, Q1.2, R11.1, S1.1, S1.2 (1) and 4 more in the pin evidence |
| 3 | RXI | JP7.11, U1.30 (PD0(RXD)) |
| 2 | TXO | JP7.12, U1.31 (PD1(TXD)) |
| 4 | VCC | C3.2, C10.1, C13.A (+), JP6.4, R1.2, R2.2, R3.2, SJ1.2, U1.18 (AVCC), U1.4 (VCC), U1.6 (VCC) |

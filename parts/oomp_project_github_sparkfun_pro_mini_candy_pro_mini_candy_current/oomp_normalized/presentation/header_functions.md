# Pro Mini Candy · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · A6 analog access

A6 reaches the corresponding AVR analog channel.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A6 | U1.19 (ADC6) |

## JP4 · A7 analog access

A7 reaches the corresponding AVR analog channel.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A7 | U1.22 (ADC7) |

## JP2 · A4 and A5

These two analog pins also support the I2C pair. Both have a resistor to VCC.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A4 | R1.1, U1.27 (PC4(ADC4/SDA)) |
| 2 | A5 | R3.1, U1.28 (PC5(ADC5/SCL)) |

## JP6 · SPI access

Access the synchronous serial bus · Exposes A0, A1, A2, A3, D10, GND, MISO and more · connects to U1 ATMEGA328 / S2 Reset

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | A0 | U1.23 (PC0(ADC0)) |
| 7 | A1 | U1.24 (PC1(ADC1)) |
| 6 | A2 | U1.25 (PC2(ADC2)) |
| 5 | A3 | U1.26 (PC3(ADC3)) |
| 12 | D10 | U1.14 (PB2(SS/OC1B)) |
| 2 | GND | C1.1, C3.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP7.9, LED1.C, Q1.2, S2.1 and 5 more in the pin evidence |
| 10 | MISO | U1.16 (PB4(MISO)) |
| 11 | MOSI | U1.15 (PB3(MOSI/OC2)) |
| 1 | RAW | C19.A (+), U2.1 (IN), U2.3 (EN) |
| 3 | RESET | C2.1, JP7.10, R2.1, S2.3, S2.4, U1.29 (PC6(/RESET)) |
| 9 | SCK | R6.1, U1.17 (PB5(SCK)) |
| 4 | VCC | C3.2, C10.1, C13.A (+), JP1.4 (VCC), R1.2, R2.2, R3.2, R11.2, U1.18 (AVCC), U1.4 (VCC), U1.6 (VCC), U2.5 (OUT) |

## JP7 · UART serial

Connect serial transmit and receive lines · Exposes D2, D3, D4, D5, D6, D7, D8 and more · connects to U1 ATMEGA328 / S2 Reset

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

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
| 9 | GND | C1.1, C3.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP6.2, LED1.C, Q1.2, S2.1 and 5 more in the pin evidence |
| 10 | RESET | C2.1, JP6.3, R2.1, S2.3, S2.4, U1.29 (PC6(/RESET)) |
| 11 | RXI | JP1.3 (TXO), U1.30 (PD0(RXD)) |
| 12 | TXO | JP1.2 (RXI), U1.31 (PD1(TXD)) |

## JP1 · UART serial

Connect serial transmit and receive lines · Exposes DTR, GND, RXI, TXO, VCC · connects to U1 ATMEGA328 / C2 0.1uF

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DTR | C2.2 |
| 5 | GND | C1.1, C3.1, C10.2, C13.C (-), C19.C (-), D3.C, JP6.2, JP7.9, LED1.C, Q1.2, S2.1, S2.2 and 4 more in the pin evidence |
| 6 | GND | C1.1, C3.1, C10.2, C13.C (-), C19.C (-), D3.C, JP6.2, JP7.9, LED1.C, Q1.2, S2.1, S2.2 and 4 more in the pin evidence |
| 3 | RXI | JP7.11, U1.30 (PD0(RXD)) |
| 2 | TXO | JP7.12, U1.31 (PD1(TXD)) |
| 4 | VCC | C3.2, C10.1, C13.A (+), JP6.4, R1.2, R2.2, R3.2, R11.2, U1.18 (AVCC), U1.4 (VCC), U1.6 (VCC), U2.5 (OUT) |

# Sparkfun Mi P Pro Mini Pack · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP10 · Control and status

Use the control or status pins · Exposes SELECT · connects to R5 10K / SJ5 D2 Jumper

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SELECT | D4.A, R5.2, SJ5.1, U3.9 (S) |

## JP2 · A4 and A5

These two analog pins also support the I2C pair. Both have a resistor to VCC.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A4 | R1.1, U1.27 (PC4(ADC4/SDA)) |
| 2 | A5 | R3.1, U1.28 (PC5(ADC5/SCL)) |

## JP3 · Additional analog inputs

A6 and A7 extend the A0 to A3 row on JP6.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A6 | U1.19 (ADC6) |
| 2 | A7 | U1.22 (ADC7) |

## JP4 · Ground access

Connect the common return · Exposes GND

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.1, C3.1, C4.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP5.1, JP5.2, JP5.3 and 18 more in the pin evidence |
| 2 | GND | C1.1, C3.1, C4.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP5.1, JP5.2, JP5.3 and 18 more in the pin evidence |
| 3 | GND | C1.1, C3.1, C4.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP5.1, JP5.2, JP5.3 and 18 more in the pin evidence |
| 4 | GND | C1.1, C3.1, C4.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP5.1, JP5.2, JP5.3 and 18 more in the pin evidence |
| 5 | GND | C1.1, C3.1, C4.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP5.1, JP5.2, JP5.3 and 18 more in the pin evidence |
| 6 | GND | C1.1, C3.1, C4.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP5.1, JP5.2, JP5.3 and 18 more in the pin evidence |
| 7 | GND | C1.1, C3.1, C4.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP5.1, JP5.2, JP5.3 and 18 more in the pin evidence |
| 8 | GND | C1.1, C3.1, C4.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP5.1, JP5.2, JP5.3 and 18 more in the pin evidence |

## JP5 · Ground access

Connect the common return · Exposes GND

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.1, C3.1, C4.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP4.1, JP4.2, JP4.3 and 18 more in the pin evidence |
| 2 | GND | C1.1, C3.1, C4.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP4.1, JP4.2, JP4.3 and 18 more in the pin evidence |
| 3 | GND | C1.1, C3.1, C4.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP4.1, JP4.2, JP4.3 and 18 more in the pin evidence |
| 4 | GND | C1.1, C3.1, C4.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP4.1, JP4.2, JP4.3 and 18 more in the pin evidence |
| 5 | GND | C1.1, C3.1, C4.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP4.1, JP4.2, JP4.3 and 18 more in the pin evidence |
| 6 | GND | C1.1, C3.1, C4.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP4.1, JP4.2, JP4.3 and 18 more in the pin evidence |
| 7 | GND | C1.1, C3.1, C4.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP4.1, JP4.2, JP4.3 and 18 more in the pin evidence |
| 8 | GND | C1.1, C3.1, C4.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP4.1, JP4.2, JP4.3 and 18 more in the pin evidence |

## JP8 · Selectable power rows

Pins 1 to 4 connect to SJ4 and pins 5 to 8 to SJ2. Both groups have VIN and VCC options.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP8-Pad1) | SJ4.2 |
| 2 | Net-(JP8-Pad1) | SJ4.2 |
| 3 | Net-(JP8-Pad1) | SJ4.2 |
| 4 | Net-(JP8-Pad1) | SJ4.2 |
| 5 | Net-(JP8-Pad5) | SJ2.2 |
| 6 | Net-(JP8-Pad5) | SJ2.2 |
| 7 | Net-(JP8-Pad5) | SJ2.2 |
| 8 | Net-(JP8-Pad5) | SJ2.2 |

## JP9 · Selectable power rows

Pins 1 to 4 connect to SJ3 and pins 5 to 8 to SJ1. Both groups have VIN and VCC options.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP9-Pad1) | SJ3.2 |
| 2 | Net-(JP9-Pad1) | SJ3.2 |
| 3 | Net-(JP9-Pad1) | SJ3.2 |
| 4 | Net-(JP9-Pad1) | SJ3.2 |
| 5 | Net-(JP9-Pad5) | SJ1.2 |
| 6 | Net-(JP9-Pad5) | SJ1.2 |
| 7 | Net-(JP9-Pad5) | SJ1.2 |
| 8 | Net-(JP9-Pad5) | SJ1.2 |

## JP6 · SPI access

Access the synchronous serial bus · Exposes A0, A1, A2, A3, D10, GND, MISO and more · connects to U1 ATMEGA328 / C2 0.1uF

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | A0 | U1.23 (PC0(ADC0)) |
| 7 | A1 | U1.24 (PC1(ADC1)) |
| 6 | A2 | U1.25 (PC2(ADC2)) |
| 5 | A3 | U1.26 (PC3(ADC3)) |
| 12 | D10 | U1.14 (PB2(SS/OC1B)) |
| 2 | GND | C1.1, C3.1, C4.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP4.1, JP4.2, JP4.3 and 25 more in the pin evidence |
| 10 | MISO | U1.16 (PB4(MISO)) |
| 11 | MOSI | U1.15 (PB3(MOSI/OC2)) |
| 3 | RESET | C2.1, JP7.10, R2.1, S1.3 (2), U1.29 (PC6(/RESET)) |
| 9 | SCK | R6.1, U1.17 (PB5(SCK)) |
| 4 | VCC | C3.2, C4.2, C10.1, C13.A (+), JP1.4 (VCC), R1.2, R2.2, R3.2, SJ1.3, SJ2.3, SJ3.3, SJ4.3 and 5 more in the pin evidence |
| 1 | VIN | C19.A (+), F1.1, SJ1.1, SJ2.1, SJ3.1, SJ4.1, U2.1 (IN), U2.3 (EN) |

## JP7 · UART serial

Connect serial transmit and receive lines · Exposes D2, D3, D4, D5, D6, D7, D8 and more · connects to U1 ATMEGA328 / U3 TS3USB221A

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | D2 | SJ5.2, U1.32 (PD2(INT0)) |
| 7 | D3 | U1.1 (PD3(INT1)) |
| 6 | D4 | U1.2 (PD4(XCK/T0)) |
| 5 | D5 | U1.9 (PD5(T1)) |
| 4 | D6 | U1.10 (PD6(AIN0)) |
| 3 | D7 | U1.11 (PD7(AIN1)) |
| 2 | D8 | U1.12 (PB0(ICP)) |
| 1 | D9 | U1.13 (PB1(OC1A)) |
| 9 | GND | C1.1, C3.1, C4.1, C10.2, C13.C (-), C19.C (-), D3.C, JP1.5 (CTS), JP1.6 (GND), JP4.1, JP4.2, JP4.3 and 25 more in the pin evidence |
| 10 | RESET | C2.1, JP6.3, R2.1, S1.3 (2), U1.29 (PC6(/RESET)) |
| 11 | RXI | U1.30 (PD0(RXD)), U3.8 (D+) |
| 12 | TXO | U1.31 (PD1(TXD)), U3.7 (D-) |

## JP1 · UART serial

Connect serial transmit and receive lines · Exposes DTR, GND, RXI_PROG, TXO_PROG, VCC · connects to C2 0.1uF / R8 1K

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DTR | C2.2 |
| 5 | GND | C1.1, C3.1, C4.1, C10.2, C13.C (-), C19.C (-), D3.C, JP4.1, JP4.2, JP4.3, JP4.4, JP4.5 and 24 more in the pin evidence |
| 6 | GND | C1.1, C3.1, C4.1, C10.2, C13.C (-), C19.C (-), D3.C, JP4.1, JP4.2, JP4.3, JP4.4, JP4.5 and 24 more in the pin evidence |
| 3 | RXI_PROG | R8.2 |
| 2 | TXO_PROG | R9.2 |
| 4 | VCC | C3.2, C4.2, C10.1, C13.A (+), JP6.4, R1.2, R2.2, R3.2, SJ1.3, SJ2.3, SJ3.3, SJ4.3 and 5 more in the pin evidence |

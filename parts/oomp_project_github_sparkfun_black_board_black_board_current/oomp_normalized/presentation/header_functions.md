# Black Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP19 · Lower digital

RX-I and TX-O with digital lines 2 to 7.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D2 | JP11.3A (3), JP11.3B (3), U4.32 (PD2(INT0)) |
| 4 | D3 | JP11.4A (4), JP11.4B (4), U4.1 (PD3(INT1)) |
| 5 | D4 | JP11.5A (5), JP11.5B (5), U4.2 (PD4(XCK/T0)) |
| 6 | D5 | JP11.6A (6), JP11.6B (6), U4.9 (PD5(T1)) |
| 7 | D6 | JP11.7A (7), JP11.7B (7), U4.10 (PD6(AIN0)) |
| 8 | D7 | JP11.8A (8), JP11.8B (8), U4.11 (PD7(AIN1)) |
| 1 | RX-I | D3.C, JP11.1A (1), JP11.1B (1), U4.30 (PD0(RXD)), U5.2 (TXO) |
| 2 | TX-O | D2.C, JP11.2A (2), JP11.2B (2), U4.31 (PD1(TXD)), U5.3 (RXI) |

## J2 · AVR programming

MISO and MOSI reach U4 with SCK, reset, ground and VCC.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C10.2, C12.2, C15.-, C16.2, C17.2, C18.2 and 28 more in the pin evidence |
| 1 | MISO | JP2.6A (6), JP2.6B (6), JP12.6, TP4.P$1 (1), U4.16 (PB4(MISO)) |
| 4 | MOSI | JP2.7A (7), JP2.7B (7), JP12.7, TP2.P$1 (1), U4.15 (PB3(MOSI/OC2)) |
| 3 | SCK | JP2.5A (5), JP2.5B (5), JP12.5, R1.1, TP5.P$1 (1), U4.17 (PB5(SCK)) |
| 2 | VCC | C2.2, C18.1, JP10.7A (7), JP10.7B (7), JP15.7, R2.2, R3.2, R6.2, R12.2, R13.2, R16.2, S2.2 and 6 more in the pin evidence |
| 5 | !RESET | C8.2, JP10.6A (6), JP10.6B (6), JP15.6, R3.1, S1.3 (2), S1.4 (2), TP6.P$1 (1), U4.29 (PC6(/RESET)) |

## JP11 · Lower digital

RX-I and TX-O with digital lines 2 to 7.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3A | D2 | JP19.3, U4.32 (PD2(INT0)) |
| 3B | D2 | JP19.3, U4.32 (PD2(INT0)) |
| 4A | D3 | JP19.4, U4.1 (PD3(INT1)) |
| 4B | D3 | JP19.4, U4.1 (PD3(INT1)) |
| 5A | D4 | JP19.5, U4.2 (PD4(XCK/T0)) |
| 5B | D4 | JP19.5, U4.2 (PD4(XCK/T0)) |
| 6A | D5 | JP19.6, U4.9 (PD5(T1)) |
| 6B | D5 | JP19.6, U4.9 (PD5(T1)) |
| 7A | D6 | JP19.7, U4.10 (PD6(AIN0)) |
| 7B | D6 | JP19.7, U4.10 (PD6(AIN0)) |
| 8A | D7 | JP19.8, U4.11 (PD7(AIN1)) |
| 8B | D7 | JP19.8, U4.11 (PD7(AIN1)) |
| 1A | RX-I | D3.C, JP19.1, U4.30 (PD0(RXD)), U5.2 (TXO) |
| 1B | RX-I | D3.C, JP19.1, U4.30 (PD0(RXD)), U5.2 (TXO) |
| 2A | TX-O | D2.C, JP19.2, U4.31 (PD1(TXD)), U5.3 (RXI) |
| 2B | TX-O | D2.C, JP19.2, U4.31 (PD1(TXD)), U5.3 (RXI) |

## JP18 · Analog inputs

Analog inputs 0 to 5. Lines 4 and 5 share SDA and SCL.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | JP13.1A (1), JP13.1B (1), U4.23 (PC0(ADC0)) |
| 2 | A1 | JP13.2A (2), JP13.2B (2), U4.24 (PC1(ADC1)) |
| 3 | A2 | JP13.3A (3), JP13.3B (3), U4.25 (PC2(ADC2)) |
| 4 | A3 | JP13.4A (4), JP13.4B (4), U4.26 (PC3(ADC3)) |
| 5 | A4/SDA | JP2.2A (2), JP2.2B (2), JP12.2, JP13.5A (5), JP13.5B (5), QW2.1, U4.27 (PC4(ADC4/SDA)) |
| 6 | A5/SCL | JP2.1A (1), JP2.1B (1), JP12.1, JP13.6A (6), JP13.6B (6), QW1.1, U4.28 (PC5(ADC5/SCL)) |

## JP13 · Analog inputs

Analog inputs 0 to 5. Lines 4 and 5 share SDA and SCL.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1A | A0 | JP18.1, U4.23 (PC0(ADC0)) |
| 1B | A0 | JP18.1, U4.23 (PC0(ADC0)) |
| 2A | A1 | JP18.2, U4.24 (PC1(ADC1)) |
| 2B | A1 | JP18.2, U4.24 (PC1(ADC1)) |
| 3A | A2 | JP18.3, U4.25 (PC2(ADC2)) |
| 3B | A2 | JP18.3, U4.25 (PC2(ADC2)) |
| 4A | A3 | JP18.4, U4.26 (PC3(ADC3)) |
| 4B | A3 | JP18.4, U4.26 (PC3(ADC3)) |
| 5A | A4/SDA | JP2.2A (2), JP2.2B (2), JP12.2, JP18.5, QW2.1, U4.27 (PC4(ADC4/SDA)) |
| 5B | A4/SDA | JP2.2A (2), JP2.2B (2), JP12.2, JP18.5, QW2.1, U4.27 (PC4(ADC4/SDA)) |
| 6A | A5/SCL | JP2.1A (1), JP2.1B (1), JP12.1, JP18.6, QW1.1, U4.28 (PC5(ADC5/SCL)) |
| 6B | A5/SCL | JP2.1A (1), JP2.1B (1), JP12.1, JP18.6, QW1.1, U4.28 (PC5(ADC5/SCL)) |

## JP15 · Shield rails

VIN, 5V, 3.3V, reset and ground.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C6.+, C16.1, J4.2, JP10.5A (5), JP10.5B (5), Q2.1 (G), Q3.1 (G), R5.2, R11.2, S2.1, S2.4, U3.5 (OUT) |
| 4 | 5V | C3.+, C4.1, IC3.2 (OUT), IC3.4 (OUT), JP10.4A (4), JP10.4B (4), Q1.2 (S), R4.2, R15.2, S2.3, S2.6, U3.1 (IN) and 1 more in the pin evidence |
| 2 | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C10.2, C12.2, C15.-, C16.2, C17.2, C18.2 and 27 more in the pin evidence |
| 3 | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C10.2, C12.2, C15.-, C16.2, C17.2, C18.2 and 27 more in the pin evidence |
| 7 | VCC | C2.2, C18.1, J2.2, JP10.7A (7), JP10.7B (7), R2.2, R3.2, R6.2, R12.2, R13.2, R16.2, S2.2 and 6 more in the pin evidence |
| 1 | VIN | C5.+, D1.C, IC3.3 (IN), JP10.1A (1), JP10.1B (1) |
| 8 | unconnected-(JP15-Pad8) | — |
| 6 | !RESET | C8.2, J2.5, JP10.6A (6), JP10.6B (6), R3.1, S1.3 (2), S1.4 (2), TP6.P$1 (1), U4.29 (PC6(/RESET)) |

## JP10 · Shield rails

VIN, 5V, 3.3V, reset and ground.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5A | 3.3V | C6.+, C16.1, J4.2, JP15.5, Q2.1 (G), Q3.1 (G), R5.2, R11.2, S2.1, S2.4, U3.5 (OUT) |
| 5B | 3.3V | C6.+, C16.1, J4.2, JP15.5, Q2.1 (G), Q3.1 (G), R5.2, R11.2, S2.1, S2.4, U3.5 (OUT) |
| 4A | 5V | C3.+, C4.1, IC3.2 (OUT), IC3.4 (OUT), JP15.4, Q1.2 (S), R4.2, R15.2, S2.3, S2.6, U3.1 (IN), U3.3 (EN) |
| 4B | 5V | C3.+, C4.1, IC3.2 (OUT), IC3.4 (OUT), JP15.4, Q1.2 (S), R4.2, R15.2, S2.3, S2.6, U3.1 (IN), U3.3 (EN) |
| 2A | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C10.2, C12.2, C15.-, C16.2, C17.2, C18.2 and 25 more in the pin evidence |
| 2B | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C10.2, C12.2, C15.-, C16.2, C17.2, C18.2 and 25 more in the pin evidence |
| 3A | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C10.2, C12.2, C15.-, C16.2, C17.2, C18.2 and 25 more in the pin evidence |
| 3B | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C10.2, C12.2, C15.-, C16.2, C17.2, C18.2 and 25 more in the pin evidence |
| 8A | — | — |
| 8B | — | — |
| 7A | VCC | C2.2, C18.1, J2.2, JP15.7, R2.2, R3.2, R6.2, R12.2, R13.2, R16.2, S2.2, S2.5 and 5 more in the pin evidence |
| 7B | VCC | C2.2, C18.1, J2.2, JP15.7, R2.2, R3.2, R6.2, R12.2, R13.2, R16.2, S2.2, S2.5 and 5 more in the pin evidence |
| 1A | VIN | C5.+, D1.C, IC3.3 (IN), JP15.1 |
| 1B | VIN | C5.+, D1.C, IC3.3 (IN), JP15.1 |
| 6A | !RESET | C8.2, J2.5, JP15.6, R3.1, S1.3 (2), S1.4 (2), TP6.P$1 (1), U4.29 (PC6(/RESET)) |
| 6B | !RESET | C8.2, J2.5, JP15.6, R3.1, S1.3 (2), S1.4 (2), TP6.P$1 (1), U4.29 (PC6(/RESET)) |

## JP12 · Upper digital

SCK, MISO and MOSI share the row with digital I/O and A4/SDA and A5/SCL.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | A4/SDA | JP2.2A (2), JP2.2B (2), JP13.5A (5), JP13.5B (5), JP18.5, QW2.1, U4.27 (PC4(ADC4/SDA)) |
| 1 | A5/SCL | JP2.1A (1), JP2.1B (1), JP13.6A (6), JP13.6B (6), JP18.6, QW1.1, U4.28 (PC5(ADC5/SCL)) |
| 3 | AREF | C1.1, JP2.3A (3), JP2.3B (3), U4.20 (AREF) |
| 10 | D8 | JP2.10A (10), JP2.10B (10), U4.12 (PB0(ICP)) |
| 9 | D9 | JP2.9A (9), JP2.9B (9), U4.13 (PB1(OC1A)) |
| 8 | D10 | JP2.8A (8), JP2.8B (8), U4.14 (PB2(SS/OC1B)) |
| 4 | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C10.2, C12.2, C15.-, C16.2, C17.2, C18.2 and 28 more in the pin evidence |
| 6 | MISO | J2.1, JP2.6A (6), JP2.6B (6), TP4.P$1 (1), U4.16 (PB4(MISO)) |
| 7 | MOSI | J2.4, JP2.7A (7), JP2.7B (7), TP2.P$1 (1), U4.15 (PB3(MOSI/OC2)) |
| 5 | SCK | J2.3, JP2.5A (5), JP2.5B (5), R1.1, TP5.P$1 (1), U4.17 (PB5(SCK)) |

## JP2 · Upper digital

SCK, MISO and MOSI share the row with digital I/O and A4/SDA and A5/SCL.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2A | A4/SDA | JP12.2, JP13.5A (5), JP13.5B (5), JP18.5, QW2.1, U4.27 (PC4(ADC4/SDA)) |
| 2B | A4/SDA | JP12.2, JP13.5A (5), JP13.5B (5), JP18.5, QW2.1, U4.27 (PC4(ADC4/SDA)) |
| 1A | A5/SCL | JP12.1, JP13.6A (6), JP13.6B (6), JP18.6, QW1.1, U4.28 (PC5(ADC5/SCL)) |
| 1B | A5/SCL | JP12.1, JP13.6A (6), JP13.6B (6), JP18.6, QW1.1, U4.28 (PC5(ADC5/SCL)) |
| 3A | AREF | C1.1, JP12.3, U4.20 (AREF) |
| 3B | AREF | C1.1, JP12.3, U4.20 (AREF) |
| 10A | D8 | JP12.10, U4.12 (PB0(ICP)) |
| 10B | D8 | JP12.10, U4.12 (PB0(ICP)) |
| 9A | D9 | JP12.9, U4.13 (PB1(OC1A)) |
| 9B | D9 | JP12.9, U4.13 (PB1(OC1A)) |
| 8A | D10 | JP12.8, U4.14 (PB2(SS/OC1B)) |
| 8B | D10 | JP12.8, U4.14 (PB2(SS/OC1B)) |
| 4A | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C10.2, C12.2, C15.-, C16.2, C17.2, C18.2 and 27 more in the pin evidence |
| 4B | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C10.2, C12.2, C15.-, C16.2, C17.2, C18.2 and 27 more in the pin evidence |
| 6A | MISO | J2.1, JP12.6, TP4.P$1 (1), U4.16 (PB4(MISO)) |
| 6B | MISO | J2.1, JP12.6, TP4.P$1 (1), U4.16 (PB4(MISO)) |
| 7A | MOSI | J2.4, JP12.7, TP2.P$1 (1), U4.15 (PB3(MOSI/OC2)) |
| 7B | MOSI | J2.4, JP12.7, TP2.P$1 (1), U4.15 (PB3(MOSI/OC2)) |
| 5A | SCK | J2.3, JP12.5, R1.1, TP5.P$1 (1), U4.17 (PB5(SCK)) |
| 5B | SCK | J2.3, JP12.5, R1.1, TP5.P$1 (1), U4.17 (PB5(SCK)) |

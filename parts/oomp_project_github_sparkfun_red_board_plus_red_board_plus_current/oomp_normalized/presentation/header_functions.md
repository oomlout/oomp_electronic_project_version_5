# Red Board Plus · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · AVR programming

CIPO and COPI reach U4 with SCK, reset, ground and VCC.

[Highlight B34](functional_blocks.html#B34) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | CIPO | JP2.6A (6), JP2.6B (6), JP12.6, TP4.P$1 (1), U4.16 (PB4(CIPO)) |
| 4 | COPI | JP2.7A (7), JP2.7B (7), JP12.7, TP2.P$1 (1), U4.15 (PB3(COPI/OC2)) |
| 6 | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C12.2, C15.-, C16.2 and 30 more in the pin evidence |
| 3 | SCK | JP2.5A (5), JP2.5B (5), JP12.5, R1.1, TP5.P$1 (1), U4.17 (PB5(SCK)) |
| 2 | VCC | C2.2, C18.1, JP10.7, JP15.7, R2.2, R3.2, R6.2, R12.2, R13.2, R16.2, S2.2, S2.5 and 5 more in the pin evidence |
| 5 | ~{RESET} | C8.2, JP10.6, JP15.6, R3.1, S1.3 (2), S1.4 (2), TP6.P$1 (1), U4.29 (PC6(/RESET)) |

## JP13 · Analog inputs

Analog inputs 0 to 5. Lines 4 and 5 share SDA and SCL.

[Highlight B35](functional_blocks.html#B35) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | JP18.1, U4.23 (PC0(ADC0)) |
| 2 | A1 | JP18.2, U4.24 (PC1(ADC1)) |
| 3 | A2 | JP18.3, U4.25 (PC2(ADC2)) |
| 4 | A3 | JP18.4, U4.26 (PC3(ADC3)) |
| 5 | A4/SDA | JP2.2A (2), JP2.2B (2), JP12.2, JP18.5, QW2.1, U4.27 (PC4(ADC4/SDA)) |
| 6 | A5/SCL | JP2.1A (1), JP2.1B (1), JP12.1, JP18.6, QW1.1, U4.28 (PC5(ADC5/SCL)) |

## JP10 · Shield rails

VIN, 5V, 3.3V, reset and ground.

[Highlight B36](functional_blocks.html#B36) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C6.+, C16.1, J4.2, JP15.5, Q2.1 (G), Q3.1 (G), R5.2, R11.2, S2.1, S2.4, U3.5 (OUT) |
| 4 | 5V | C3.+, C4.1, IC3.2 (OUT), IC3.4 (OUT), JP15.4, Q1.2 (S), R4.2, R15.2, S2.3, S2.6, U3.1 (IN), U3.3 (EN) |
| 2 | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C12.2, C15.-, C16.2 and 29 more in the pin evidence |
| 3 | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C12.2, C15.-, C16.2 and 29 more in the pin evidence |
| 7 | VCC | C2.2, C18.1, J2.2, JP15.7, R2.2, R3.2, R6.2, R12.2, R13.2, R16.2, S2.2, S2.5 and 5 more in the pin evidence |
| 1 | VIN | C5.+, D1.C, IC3.3 (IN), JP15.1 |
| 8 | unconnected-(JP10-Pad8) | — |
| 6 | ~{RESET} | C8.2, J2.5, JP15.6, R3.1, S1.3 (2), S1.4 (2), TP6.P$1 (1), U4.29 (PC6(/RESET)) |

## JP2 · Upper digital

SCK, CIPO and COPI share the row with digital I/O and A4/SDA and A5/SCL.

[Highlight B37](functional_blocks.html#B37) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2A | A4/SDA | JP12.2, JP13.5, JP18.5, QW2.1, U4.27 (PC4(ADC4/SDA)) |
| 2B | A4/SDA | JP12.2, JP13.5, JP18.5, QW2.1, U4.27 (PC4(ADC4/SDA)) |
| 1A | A5/SCL | JP12.1, JP13.6, JP18.6, QW1.1, U4.28 (PC5(ADC5/SCL)) |
| 1B | A5/SCL | JP12.1, JP13.6, JP18.6, QW1.1, U4.28 (PC5(ADC5/SCL)) |
| 3A | AREF | C1.1, JP12.3, U4.20 (AREF) |
| 3B | AREF | C1.1, JP12.3, U4.20 (AREF) |
| 6A | CIPO | J2.1, JP12.6, TP4.P$1 (1), U4.16 (PB4(CIPO)) |
| 6B | CIPO | J2.1, JP12.6, TP4.P$1 (1), U4.16 (PB4(CIPO)) |
| 7A | COPI | J2.4, JP12.7, TP2.P$1 (1), U4.15 (PB3(COPI/OC2)) |
| 7B | COPI | J2.4, JP12.7, TP2.P$1 (1), U4.15 (PB3(COPI/OC2)) |
| 10A | D8 | JP12.10, U4.12 (PB0(ICP)) |
| 10B | D8 | JP12.10, U4.12 (PB0(ICP)) |
| 9A | D9 | JP12.9, U4.13 (PB1(OC1A)) |
| 9B | D9 | JP12.9, U4.13 (PB1(OC1A)) |
| 8A | D10 | JP12.8, U4.14 (PB2(SS/OC1B)) |
| 8B | D10 | JP12.8, U4.14 (PB2(SS/OC1B)) |
| 4A | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C12.2, C15.-, C16.2 and 29 more in the pin evidence |
| 4B | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C12.2, C15.-, C16.2 and 29 more in the pin evidence |
| 5A | SCK | J2.3, JP12.5, R1.1, TP5.P$1 (1), U4.17 (PB5(SCK)) |
| 5B | SCK | J2.3, JP12.5, R1.1, TP5.P$1 (1), U4.17 (PB5(SCK)) |

## J1 · Extra analog

A6 and A7 reach U4. DNP.

[Highlight B38](functional_blocks.html#B38) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A6 | U4.19 (ADC6) |
| 2 | A7 | U4.22 (ADC7) |

## JP12 · Upper digital

SCK, CIPO and COPI share the row with digital I/O and A4/SDA and A5/SCL. DNP.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | A4/SDA | JP2.2A (2), JP2.2B (2), JP13.5, JP18.5, QW2.1, U4.27 (PC4(ADC4/SDA)) |
| 1 | A5/SCL | JP2.1A (1), JP2.1B (1), JP13.6, JP18.6, QW1.1, U4.28 (PC5(ADC5/SCL)) |
| 3 | AREF | C1.1, JP2.3A (3), JP2.3B (3), U4.20 (AREF) |
| 6 | CIPO | J2.1, JP2.6A (6), JP2.6B (6), TP4.P$1 (1), U4.16 (PB4(CIPO)) |
| 7 | COPI | J2.4, JP2.7A (7), JP2.7B (7), TP2.P$1 (1), U4.15 (PB3(COPI/OC2)) |
| 10 | D8 | JP2.10A (10), JP2.10B (10), U4.12 (PB0(ICP)) |
| 9 | D9 | JP2.9A (9), JP2.9B (9), U4.13 (PB1(OC1A)) |
| 8 | D10 | JP2.8A (8), JP2.8B (8), U4.14 (PB2(SS/OC1B)) |
| 4 | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C12.2, C15.-, C16.2 and 30 more in the pin evidence |
| 5 | SCK | J2.3, JP2.5A (5), JP2.5B (5), R1.1, TP5.P$1 (1), U4.17 (PB5(SCK)) |

## JP15 · Shield rails

VIN, 5V, 3.3V, reset and ground. DNP.

[Highlight B40](functional_blocks.html#B40) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C6.+, C16.1, J4.2, JP10.5, Q2.1 (G), Q3.1 (G), R5.2, R11.2, S2.1, S2.4, U3.5 (OUT) |
| 4 | 5V | C3.+, C4.1, IC3.2 (OUT), IC3.4 (OUT), JP10.4, Q1.2 (S), R4.2, R15.2, S2.3, S2.6, U3.1 (IN), U3.3 (EN) |
| 2 | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C12.2, C15.-, C16.2 and 29 more in the pin evidence |
| 3 | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C12.2, C15.-, C16.2 and 29 more in the pin evidence |
| 7 | VCC | C2.2, C18.1, J2.2, JP10.7, R2.2, R3.2, R6.2, R12.2, R13.2, R16.2, S2.2, S2.5 and 5 more in the pin evidence |
| 1 | VIN | C5.+, D1.C, IC3.3 (IN), JP10.1 |
| 8 | unconnected-(JP15-Pad8) | — |
| 6 | ~{RESET} | C8.2, J2.5, JP10.6, R3.1, S1.3 (2), S1.4 (2), TP6.P$1 (1), U4.29 (PC6(/RESET)) |

## JP18 · Analog inputs

Analog inputs 0 to 5. Lines 4 and 5 share SDA and SCL. DNP.

[Highlight B41](functional_blocks.html#B41) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | JP13.1, U4.23 (PC0(ADC0)) |
| 2 | A1 | JP13.2, U4.24 (PC1(ADC1)) |
| 3 | A2 | JP13.3, U4.25 (PC2(ADC2)) |
| 4 | A3 | JP13.4, U4.26 (PC3(ADC3)) |
| 5 | A4/SDA | JP2.2A (2), JP2.2B (2), JP12.2, JP13.5, QW2.1, U4.27 (PC4(ADC4/SDA)) |
| 6 | A5/SCL | JP2.1A (1), JP2.1B (1), JP12.1, JP13.6, QW1.1, U4.28 (PC5(ADC5/SCL)) |

## JP19 · Lower digital

RX-I and TX-O with digital lines 2 to 7. DNP.

[Highlight B42](functional_blocks.html#B42) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D2 | JP11.3, U4.32 (PD2(INT0)) |
| 4 | D3 | JP11.4, U4.1 (PD3(INT1)) |
| 5 | D4 | JP11.5, U4.2 (PD4(XCK/T0)) |
| 6 | D5 | JP11.6, U4.9 (PD5(T1)) |
| 7 | D6 | JP11.7, U4.10 (PD6(AIN0)) |
| 8 | D7 | JP11.8, U4.11 (PD7(AIN1)) |
| 1 | RX-I | D3.C, JP11.1, U1.2 (TXO), U4.30 (PD0(RXD)) |
| 2 | TX-O | D2.C, JP11.2, U1.3 (RXI), U4.31 (PD1(TXD)) |

## JP11 · Lower digital

RX-I and TX-O with digital lines 2 to 7.

[Highlight B43](functional_blocks.html#B43) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D2 | JP19.3, U4.32 (PD2(INT0)) |
| 4 | D3 | JP19.4, U4.1 (PD3(INT1)) |
| 5 | D4 | JP19.5, U4.2 (PD4(XCK/T0)) |
| 6 | D5 | JP19.6, U4.9 (PD5(T1)) |
| 7 | D6 | JP19.7, U4.10 (PD6(AIN0)) |
| 8 | D7 | JP19.8, U4.11 (PD7(AIN1)) |
| 1 | RX-I | D3.C, JP19.1, U1.2 (TXO), U4.30 (PD0(RXD)) |
| 2 | TX-O | D2.C, JP19.2, U1.3 (RXI), U4.31 (PD1(TXD)) |

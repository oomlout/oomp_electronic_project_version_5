# Red Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP13 · I²C access

Connect a controller to the clock and data pair · Exposes AD0, AD1, AD2, AD3, AD4/SDA, AD5/SCL · connects to U4 ATMEGA328P_TQFP

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1A | AD0 | U4.23 (PC0(ADC0)) |
| 1B | AD0 | U4.23 (PC0(ADC0)) |
| 2A | AD1 | U4.24 (PC1(ADC1)) |
| 2B | AD1 | U4.24 (PC1(ADC1)) |
| 3A | AD2 | U4.25 (PC2(ADC2)) |
| 3B | AD2 | U4.25 (PC2(ADC2)) |
| 4A | AD3 | U4.26 (PC3(ADC3)) |
| 4B | AD3 | U4.26 (PC3(ADC3)) |
| 5A | AD4/SDA | JP2.2A (2), JP2.2B (2), U4.27 (PC4(ADC4/SDA)) |
| 5B | AD4/SDA | JP2.2A (2), JP2.2B (2), U4.27 (PC4(ADC4/SDA)) |
| 6A | AD5/SCL | JP2.1A (1), JP2.1B (1), U4.28 (PC5(ADC5/SCL)) |
| 6B | AD5/SCL | JP2.1A (1), JP2.1B (1), U4.28 (PC5(ADC5/SCL)) |

## JP11 · UART serial

Connect serial transmit and receive lines · Exposes IO2, IO3, IO4, IO5, IO6, IO7, RX-I and more · connects to U4 ATMEGA328P_TQFP

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3A | IO2 | U4.32 (PD2(INT0)) |
| 3B | IO2 | U4.32 (PD2(INT0)) |
| 4A | IO3 | U4.1 (PD3(INT1)) |
| 4B | IO3 | U4.1 (PD3(INT1)) |
| 5A | IO4 | U4.2 (PD4(XCK/T0)) |
| 5B | IO4 | U4.2 (PD4(XCK/T0)) |
| 6A | IO5 | U4.9 (PD5(T1)) |
| 6B | IO5 | U4.9 (PD5(T1)) |
| 7A | IO6 | U4.10 (PD6(AIN0)) |
| 7B | IO6 | U4.10 (PD6(AIN0)) |
| 8A | IO7 | U4.11 (PD7(AIN1)) |
| 8B | IO7 | U4.11 (PD7(AIN1)) |
| 1A | RX-I | R8.1, U4.30 (PD0(RXD)) |
| 1B | RX-I | R8.1, U4.30 (PD0(RXD)) |
| 2A | TX-O | R9.1, U4.31 (PD1(TXD)) |
| 2B | TX-O | R9.1, U4.31 (PD1(TXD)) |

## JP10 · Control and status

Use the control or status pins · Exposes 3.3V, 5V, GND, RESET, VIN · connects to S1 RESET / C8 0.1uF

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5A | 3.3V | C6.+, C7.1, U2.5 (OUT) |
| 5B | 3.3V | C6.+, C7.1, U2.5 (OUT) |
| 4A | 5V | C2.2, C3.+, C4.1, IC3.2 (OUT), IC3.4 (OUT), J2.2, Q1.2 (S), R2.2, R3.2, R4.2, R6.1, R7.1 and 12 more in the pin evidence |
| 4B | 5V | C2.2, C3.+, C4.1, IC3.2 (OUT), IC3.4 (OUT), J2.2, Q1.2 (S), R2.2, R3.2, R4.2, R6.1, R7.1 and 12 more in the pin evidence |
| 7A | 5V | C2.2, C3.+, C4.1, IC3.2 (OUT), IC3.4 (OUT), J2.2, Q1.2 (S), R2.2, R3.2, R4.2, R6.1, R7.1 and 12 more in the pin evidence |
| 7B | 5V | C2.2, C3.+, C4.1, IC3.2 (OUT), IC3.4 (OUT), J2.2, Q1.2 (S), R2.2, R3.2, R4.2, R6.1, R7.1 and 12 more in the pin evidence |
| 2A | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C12.2, C13.2, C14.2 and 42 more in the pin evidence |
| 2B | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C12.2, C13.2, C14.2 and 42 more in the pin evidence |
| 3A | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C12.2, C13.2, C14.2 and 42 more in the pin evidence |
| 3B | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C12.2, C13.2, C14.2 and 42 more in the pin evidence |
| 8A | — | — |
| 8B | — | — |
| 6A | RESET | C8.2, J2.5, R3.1, S1.3, S1.4, TP6.P$1 (1), U4.29 (PC6(/RESET)) |
| 6B | RESET | C8.2, J2.5, R3.1, S1.3, S1.4, TP6.P$1 (1), U4.29 (PC6(/RESET)) |
| 1A | VIN | C5.+, D1.C, IC3.3 (IN) |
| 1B | VIN | C5.+, D1.C, IC3.3 (IN) |

## JP2 · I²C access + SPI access

Exposes AD4/SDA, AD5/SCL, AREF, GND, IO8, IO9, MISO and more · connects to U4 ATMEGA328P_TQFP / J2 ICSP

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2A | AD4/SDA | JP13.5A (5), JP13.5B (5), U4.27 (PC4(ADC4/SDA)) |
| 2B | AD4/SDA | JP13.5A (5), JP13.5B (5), U4.27 (PC4(ADC4/SDA)) |
| 1A | AD5/SCL | JP13.6A (6), JP13.6B (6), U4.28 (PC5(ADC5/SCL)) |
| 1B | AD5/SCL | JP13.6A (6), JP13.6B (6), U4.28 (PC5(ADC5/SCL)) |
| 3A | AREF | C1.1, U4.20 (AREF) |
| 3B | AREF | C1.1, U4.20 (AREF) |
| 4A | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C12.2, C13.2, C14.2 and 44 more in the pin evidence |
| 4B | GND | C1.2, C2.1, C3.-, C4.2, C5.-, C6.-, C7.2, C9.2, C10.2, C12.2, C13.2, C14.2 and 44 more in the pin evidence |
| 10A | IO8 | U4.12 (PB0(ICP)) |
| 10B | IO8 | U4.12 (PB0(ICP)) |
| 9A | IO9 | U4.13 (PB1(OC1A)) |
| 9B | IO9 | U4.13 (PB1(OC1A)) |
| 6A | MISO | J2.1, TP4.P$1 (1), U4.16 (PB4(MISO)) |
| 6B | MISO | J2.1, TP4.P$1 (1), U4.16 (PB4(MISO)) |
| 7A | MOSI | J2.4, TP2.P$1 (1), U4.15 (PB3(MOSI/OC2)) |
| 7B | MOSI | J2.4, TP2.P$1 (1), U4.15 (PB3(MOSI/OC2)) |
| 5A | SCK | J2.3, R1.1, TP5.P$1 (1), U4.17 (PB5(SCK)) |
| 5B | SCK | J2.3, R1.1, TP5.P$1 (1), U4.17 (PB5(SCK)) |
| 8A | SS | U4.14 (PB2(SS/OC1B)) |
| 8B | SS | U4.14 (PB2(SS/OC1B)) |

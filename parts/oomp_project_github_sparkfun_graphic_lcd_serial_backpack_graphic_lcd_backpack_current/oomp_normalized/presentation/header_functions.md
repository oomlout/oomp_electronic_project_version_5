# Graphic LCD Backpack · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Control and status

Use the control or status pins · Exposes 5V, A, CS1, CS2, D/I, DB0, DB1 and more · connects to JP4 M10X2SPECIAL / U2 ATMEGA168

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/display`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | C1.1, C2.2, C4.A (+), JP4.3, Q1.2 (E), R1.2, R3.3 (CW), U$2.2, U1.5 (OUT), U2.18 (AVCC), U2.20 (AREF), U2.4 (VCC) and 1 more in the pin evidence |
| 19 | A | Q1.3 (C) |
| 13 | CS1 | JP4.10, U2.27 (PC4(ADC4/SDA)) |
| 12 | CS2 | JP4.11, U2.28 (PC5(ADC5/SCL)) |
| 16 | D/I | JP4.7, U2.24 (PC1(ADC1)) |
| 4 | DB0 | JP4.12, U2.12 (PB0(ICP)) |
| 5 | DB1 | JP4.13, U2.13 (PB1(OC1A)) |
| 6 | DB2 | JP4.14, U2.32 (PD2(INT0)) |
| 7 | DB3 | JP4.15, U2.1 (PD3(INT1)) |
| 8 | DB4 | JP4.16, U2.2 (PD4(XCK/T0)) |
| 9 | DB5 | JP4.17, U2.9 (PD5(T1)) |
| 10 | DB6 | JP4.18, U2.10 (PD6(AIN0)) |
| 11 | DB7 | JP4.19, U2.11 (PD7(AIN1)) |
| 17 | EN | JP4.6, U2.23 (PC0(ADC0)) |
| 2 | GND | C1.2, C2.1, C4.C (-), JP1.3, JP2.3, JP4.1, JP4.2, R4.1, U$2.6, U1.2 (GND), U2.21 (GND), U2.3 (GND) and 2 more in the pin evidence |
| 20 | GND | C1.2, C2.1, C4.C (-), JP1.3, JP2.3, JP4.1, JP4.2, R4.1, U$2.6, U1.2 (GND), U2.21 (GND), U2.3 (GND) and 2 more in the pin evidence |
| 15 | R/W | JP4.8, U2.25 (PC2(ADC2)) |
| 14 | RESET | JP4.9, U2.26 (PC3(ADC3)) |
| 3 | V0 | JP4.4, R3.2 (WIPER) |
| 18 | VEE | JP4.5, R3.1 (CCW) |

## JP2 · UART serial

Connect serial transmit and receive lines · Exposes GND, RXD, TXD, VIN · connects to JP1 M04SMD / U2 ATMEGA168

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.1, C4.C (-), JP1.3, JP3.2, JP3.20, JP4.1, JP4.2, R4.1, U$2.6, U1.2 (GND), U2.21 (GND) and 3 more in the pin evidence |
| 1 | RXD | JP1.1, TP1.P$1 (1), U2.30 (PD0(RXD)) |
| 2 | TXD | JP1.2, TP2.P$1 (1), U2.31 (PD1(TXD)) |
| 4 | VIN | JP1.4, TP3.P$1 (1), U1.1 (IN), U1.3 (EN) |

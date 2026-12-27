# Adafruit Pro Trinket 5v0 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Analog channels A6 and A7

Connect analog inputs to the two extra ADC channels on the ATmega328P.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A6 | IC1.19 (ADC6) |
| 2 | A7 | IC1.22 (ADC7) |

## JP1 · UART serial

Connect serial transmit and receive lines · Exposes +5V, D3, D4, D5, D6, D8, GND and more · connects to IC1 ATmega328P / Q1 reset

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | +5V | C8.1, D2.C, IC1.18 (AVCC), IC1.4 (VCC), IC1.6 (VCC), IC2.5 (VOUT), R3.2, R4.2, R6.2 |
| 9 | D3 | IC1.1 (PD3(INT1)) |
| 8 | D4 | IC1.2 (PD4(XCK/T0)) |
| 7 | D5 | IC1.9 (PD5(T1)) |
| 6 | D6 | IC1.10 (PD6(AIN0)) |
| 5 | D8 | IC1.12 (PB0(ICP)) |
| 2 | GND | B1.C, BAT0.1, C1.2, C2.2, C8.2, CN1.BASE@1 (GND), CN1.BASE@2 (GND), CN1.GND, CN1.SPRT@1 (GND), CN1.SPRT@2 (GND), CN1.SPRT@3 (GND), CN1.SPRT@4 (GND) and 13 more in the pin evidence |
| 12 | RESET | C3.1, IC1.29 (PC6(/RESET)), Q1.A (P), Q1.A' (P1), R6.1 |
| 11 | RXD | FTDI0.4, IC1.30 (PD0(RXD)) |
| 10 | TXD | FTDI0.5, IC1.31 (PD1(TXD)) |
| 1 | VBAT | BAT0.2, C1.1, IC2.1 (VIN), IC2.3 (EN) |
| 3 | VBUS | CN1.VBUS, D2.A, FTDI0.3 |

## JP4 · Digital I/O

Connect external digital inputs or outputs · Exposes A0, A1, A2, A3, A4, A5, AREF and more · connects to IC1 ATmega328P

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | A0 | IC1.23 (PC0(ADC0)) |
| 8 | A1 | IC1.24 (PC1(ADC1)) |
| 9 | A2 | IC1.25 (PC2(ADC2)) |
| 10 | A3 | IC1.26 (PC3(ADC3)) |
| 11 | A4 | IC1.27 (PC4(ADC4/SDA)) |
| 12 | A5 | IC1.28 (PC5(ADC5/SCL)) |
| 6 | AREF | C2.1, IC1.20 (AREF) |
| 1 | D9 | IC1.13 (PB1(OC1A)) |
| 2 | D10 | IC1.14 (PB2(SS/OC1B)) |
| 3 | D11 | IC1.15 (PB3(MOSI/OC2)) |
| 4 | D12 | IC1.16 (PB4(MISO)) |
| 5 | D13 | IC1.17 (PB5(SCK)), R5.2 |

## FTDI0 · UART serial

Connect serial transmit and receive lines · Exposes DTR/RTS, GND, RXD, TXD, VBUS · connects to IC1 ATmega328P / C3 0.1uF

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/uart`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | DTR/RTS | C3.2 |
| 1 | GND | B1.C, BAT0.1, C1.2, C2.2, C8.2, CN1.BASE@1 (GND), CN1.BASE@2 (GND), CN1.GND, CN1.SPRT@1 (GND), CN1.SPRT@2 (GND), CN1.SPRT@3 (GND), CN1.SPRT@4 (GND) and 12 more in the pin evidence |
| 2 | GND | B1.C, BAT0.1, C1.2, C2.2, C8.2, CN1.BASE@1 (GND), CN1.BASE@2 (GND), CN1.GND, CN1.SPRT@1 (GND), CN1.SPRT@2 (GND), CN1.SPRT@3 (GND), CN1.SPRT@4 (GND) and 12 more in the pin evidence |
| 4 | RXD | IC1.30 (PD0(RXD)), JP1.11 |
| 5 | TXD | IC1.31 (PD1(TXD)), JP1.10 |
| 3 | VBUS | CN1.VBUS, D2.A, JP1.3 |

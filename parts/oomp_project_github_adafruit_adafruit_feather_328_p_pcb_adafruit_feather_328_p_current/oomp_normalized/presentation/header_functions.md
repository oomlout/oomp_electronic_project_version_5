# Adafruit Feather 328 P · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · I²C access

Connect a controller to the clock and data pair · Exposes A4/SDA, A5/SCL, D2, D3, D4, D5, D6 and more · connects to IC2 ATMEGA328P / U2 AP2112-3.3

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | A4/SDA | IC2.27 (PC4(ADC4/SDA)) |
| 11 | A5/SCL | IC2.28 (PC5(ADC5/SCL)) |
| 6 | D2 | IC2.32 (PD2(INT0)) |
| 5 | D3 | IC2.1 (PD3(INT1)) |
| 4 | D4 | IC2.2 (PD4(XCK/T0)) |
| 10 | D5 | IC2.9 (PD5(T1)) |
| 9 | D6 | IC2.10 (PD6(AIN0)) |
| 8 | D9 | IC2.13 (PB1(OC1A)) |
| 7 | D10 | IC2.14 (PB2(SS/OC1B)) |
| 2 | EN | R5.8 (2), U2.3 (EN) |
| 1 | VBAT | C3.1, Q3.3 (D), R5.2 (1), U3.3 (VBAT), X1.2 |
| 3 | VBUS | C8.2, CHG0.A, D4.A, IC1.7 (REGIN), IC1.8 (VBUS), Q3.1 (G), R5.4 (1), R6.2, R7.2, U3.4 (VDD), X4.VBUS |

## JP1 · SPI access + UART serial

Exposes 3.3V, A0, A1, A2, A3, A6, A7 and more · connects to IC2 ATMEGA328P / SW2 KMR2

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 15 | 3.3V | C1.1, C2.1, C9.2, C10.2, IC2.18 (AVCC), IC2.4 (VCC), IC2.6 (VCC), R8.2, U2.5 (OUT) |
| 12 | A0 | IC2.23 (PC0(ADC0)) |
| 11 | A1 | IC2.24 (PC1(ADC1)) |
| 10 | A2 | IC2.25 (PC2(ADC2)) |
| 9 | A3 | IC2.26 (PC3(ADC3)) |
| 8 | A6 | IC2.19 (ADC6), R5.6 (2), R5.7 (2) |
| 7 | A7 | IC2.22 (ADC7) |
| 14 | AREF | C4.2, IC2.20 (AREF) |
| 3 | D0/RX | IC2.30 (PD0(RXD)), R1.1 |
| 2 | D1/TX | IC1.20 (RXD), IC2.31 (PD1(TXD)) |
| 1 | D7 | IC2.11 (PD7(AIN1)) |
| 5 | D11/MOSI | IC2.15 (PB3(MOSI/OC2)) |
| 4 | D12/MISO | IC2.16 (PB4(MISO)) |
| 6 | D13/SCK | IC2.17 (PB5(SCK)), R10.1 |
| 13 | GND | C1.2, C2.2, C3.2, C4.1, C6.2, C7.2, C8.1, C9.1, C10.1, C11.2, D3.C, IC1.18 (CTS) and 22 more in the pin evidence |
| 16 | RESET | C5.2, IC2.29 (PC6(/RESET)), R8.1, SW2.B (S), SW2.B' (S1) |

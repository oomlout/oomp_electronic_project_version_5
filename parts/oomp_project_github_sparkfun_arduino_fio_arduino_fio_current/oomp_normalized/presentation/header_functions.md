# Arduino Fio · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Battery access

Access the battery connections · Exposes GND, VBATT

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/battery`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.2, C6.2, C9.2, C10.2, D1.C, D2.C, D3.C, JP1.2, JP3.1, JP4.6, JP5.1 and 12 more in the pin evidence |
| 2 | VBATT | C10.1, F1.1, JP3.2, U1.3 (VBAT) |

## JP8 · XBee flow control

CTS connects to the radio flow-control pin.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | CTS | U4.12 (CTS) |

## JP9 · XBee sleep request

SLEEP_RQ reaches the radio sleep control.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SLEEP_RQ | U4.9 (DTR) |

## JP6 · USB input rail

USB_VIN and ground expose the charger input at X1.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.C (-), C2.2, C6.2, C9.2, C10.2, D1.C, D2.C, D3.C, JP1.2, JP2.1, JP3.1, JP4.6 and 12 more in the pin evidence |
| 2 | USB_VIN | C9.1, D4.A, U1.4 (VIN), X1.VBUS |

## JP7 · Power switch contacts

The two contacts span S2 between the fused battery and regulator input.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(S2-P) | S2.2 (P), U2.1 (IN), U2.3 (EN) |
| 2 | Net-(S2-S) | F1.2, S2.3 (S) |

## JP1 · SPI access

Access the synchronous serial bus · Exposes D2, D3, D4, D5, D6, D7, D8 and more · connects to U3 ATMEGA328 / JP4 AVR_SPI

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D2 | U3.32 (PD2(INT0)) |
| 4 | D3 | U3.1 (PD3(INT1)) |
| 5 | D4 | U3.2 (PD4(XCK/T0)) |
| 6 | D5 | U3.9 (PD5(T1)) |
| 7 | D6 | U3.10 (PD6(AIN0)) |
| 8 | D7 | U3.11 (PD7(AIN1)) |
| 9 | D8 | U3.12 (PB0(ICP)) |
| 10 | D9 | U3.13 (PB1(OC1A)) |
| 11 | D10 | U3.14 (PB2(SS/OC1B)) |
| 2 | GND | C1.C (-), C2.2, C6.2, C9.2, C10.2, D1.C, D2.C, D3.C, JP2.1, JP3.1, JP4.6, JP5.1 and 12 more in the pin evidence |
| 13 | MISO | JP4.1, U3.16 (PB4(MISO)) |
| 12 | MOSI | JP4.4, U3.15 (PB3(MOSI/OC2)) |
| 14 | SCK | JP4.3, R1.1, U3.17 (PB5(SCK)) |
| 1 | VCC | C1.A (+), C2.1, JP4.2, JP5.3, R4.2, U2.5 (OUT), U3.18 (AVCC), U3.4 (VCC), U3.6 (VCC), U4.1 (VDD) |

## JP5 · UART serial

Connect serial transmit and receive lines · Exposes A0, A1, A2, A3, A4, A5, A6 and more · connects to U3 ATMEGA328 / C3 0.1uF

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | A0 | U3.23 (PC0(ADC0)) |
| 8 | A1 | U3.24 (PC1(ADC1)) |
| 9 | A2 | U3.25 (PC2(ADC2)) |
| 10 | A3 | U3.26 (PC3(ADC3)) |
| 11 | A4 | U3.27 (PC4(ADC4/SDA)) |
| 12 | A5 | U3.28 (PC5(ADC5/SCL)) |
| 13 | A6 | U3.19 (ADC6) |
| 14 | A7 | U3.22 (ADC7) |
| 2 | AREF | C6.1, U3.20 (AREF) |
| 6 | DTR | C3.1, SJ1.2 |
| 1 | GND | C1.C (-), C2.2, C6.2, C9.2, C10.2, D1.C, D2.C, D3.C, JP1.2, JP2.1, JP3.1, JP4.6 and 12 more in the pin evidence |
| 4 | RXI | U3.30 (PD0(RXD)), U4.2 (DOUT) |
| 5 | TXO | R8.1, U3.31 (PD1(TXD)) |
| 3 | VCC | C1.A (+), C2.1, JP1.1, JP4.2, R4.2, U2.5 (OUT), U3.18 (AVCC), U3.4 (VCC), U3.6 (VCC), U4.1 (VDD) |

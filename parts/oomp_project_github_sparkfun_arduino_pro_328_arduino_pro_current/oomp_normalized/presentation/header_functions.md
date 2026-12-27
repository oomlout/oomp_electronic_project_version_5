# Arduino Pro · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Analog inputs

All six analog lines from channel 0 through channel 5 reach the AVR.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | U1.23 (PC0(ADC0)) |
| 2 | A1 | U1.24 (PC1(ADC1)) |
| 3 | A2 | U1.25 (PC2(ADC2)) |
| 4 | A3 | U1.26 (PC3(ADC3)) |
| 5 | A4 | U1.27 (PC4(ADC4/SDA)) |
| 6 | A5 | U1.28 (PC5(ADC5/SCL)) |

## J1 · GPIO and UART

RX-IP and TX-OP reach the AVR side of R1 and R3 beside D2 to D7.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D2 | U1.32 (PD2(INT0)) |
| 4 | D3 | U1.1 (PD3(INT1)) |
| 5 | D4 | B1.- (2), U1.2 (PD4(XCK/T0)) |
| 6 | D5 | B1.+ (1), U1.9 (PD5(T1)) |
| 7 | D6 | U1.10 (PD6(AIN0)) |
| 8 | D7 | U1.11 (PD7(AIN1)) |
| 2 | RX-IP | R1.1 |
| 1 | TX-OP | R3.1 |

## JP6 · Battery contacts

LIPO and ground repeat the JP1 battery connection upstream of S1.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.1, C3.1, C10.2, C13.C (-), C19.C (-), D3.C, J3.7, J4.4, J4.5, JP1.1, JP3.6, JP4.GND and 12 more in the pin evidence |
| 2 | LIPO | JP1.2, S1.1 (O) |

## JP7 · Power rails

Exposes GND, RAW

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.1, C3.1, C10.2, C13.C (-), C19.C (-), D3.C, J3.7, J4.4, J4.5, JP1.1, JP3.6, JP4.GND and 12 more in the pin evidence |
| 2 | RAW | JP4.PWR, S1.3 (S) |

## J3 · SPI access

Access the synchronous serial bus · Exposes AREF, D8, D9, D10, GND, MISO, MOSI and more · connects to U1 ATMEGA328 / JP3 ISP

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | AREF | C1.2, U1.20 (AREF) |
| 1 | D8 | U1.12 (PB0(ICP)) |
| 2 | D9 | U1.13 (PB1(OC1A)) |
| 3 | D10 | U1.14 (PB2(SS/OC1B)) |
| 7 | GND | C1.1, C3.1, C10.2, C13.C (-), C19.C (-), D3.C, J4.4, J4.5, JP1.1, JP3.6, JP4.GND, JP4.GNDBREAK and 12 more in the pin evidence |
| 5 | MISO | JP3.1, U1.16 (PB4(MISO)) |
| 4 | MOSI | JP3.4, U1.15 (PB3(MOSI/OC2)) |
| 6 | SCK | JP3.3, R6.1, U1.17 (PB5(SCK)) |

## J4 · Control and status

Use the control or status pins · Exposes GND, RESET, VCC, VIN · connects to S2 Reset / C2 0.1uF

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.1, C3.1, C10.2, C13.C (-), C19.C (-), D3.C, J3.7, JP1.1, JP3.6, JP4.GND, JP4.GNDBREAK, JP6.1 and 11 more in the pin evidence |
| 5 | GND | C1.1, C3.1, C10.2, C13.C (-), C19.C (-), D3.C, J3.7, JP1.1, JP3.6, JP4.GND, JP4.GNDBREAK, JP6.1 and 11 more in the pin evidence |
| 1 | RESET | C2.2, JP3.5, R2.1, S2.3, S2.4, U1.29 (PC6(/RESET)) |
| 2 | VCC | C3.2, C10.1, C13.A (+), JP3.2, JP9.4 (VCC), R2.2, R11.2, U1.18 (AVCC), U1.4 (VCC), U1.6 (VCC), U2.5 (OUT) |
| 3 | VCC | C3.2, C10.1, C13.A (+), JP3.2, JP9.4 (VCC), R2.2, R11.2, U1.18 (AVCC), U1.4 (VCC), U1.6 (VCC), U2.5 (OUT) |
| 6 | VIN | C19.A (+), F1.2, U2.1 (IN), U2.3 (EN) |

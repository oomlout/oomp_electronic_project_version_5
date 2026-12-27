# Arduino Fio · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP6 · External charge

USB_VCC reaches charger U1 and X2, plus ground.

[Highlight B25](functional_blocks.html#B25) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C4.1, C5.2, C7.2, C8.1, C11.1, D1.C, D2.C, D3.C, D5.C, D6.C, JP1.2, JP2.1 and 22 more in the pin evidence |
| 2 | USB_VCC | C11.2, U5.2 (UVCC), U5.7 (VBUS), X2.VBUS (VCC), C9.1, D4.A, SJ2.2, U1.4 (VIN) |

## JP14 · External power

VBATT and ground shared with JP3 and U1.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C4.1, C5.2, C7.2, C8.1, C11.1, D1.C, D2.C, D3.C, D5.C, D6.C, JP1.2, JP2.1 and 22 more in the pin evidence |
| 2 | VBATT | R14.2, C1.A (+), F1.1, JP3.2, U1.3 (VBAT) |

## JP7 · External switch

Connects across S2 from the F1 side of VBATT to RAW.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | Net-(S2-S) | F1.2, S2.3 (S) |
| 1 | RAW | S2.2 (P), SJ2.1, U6.1 (IN), U6.3 (EN) |

## JP8 · XBee CTS

Single contact for U4 CTS.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | CTS | U4.12 (CTS) |

## JP9 · Sleep request

Single contact for U4 SLEEP_RQ.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SLEEP_RQ | U4.9 (DTR) |

## JP1 · Digital row

U5 D2-11, D17 and SCK with 3.3V and ground. SCK joins JP4. Remaining SPI lines reach JP2.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | JP2.3, JP4.2, R6.2, U4.1 (VDD), U5.14 (VCC), U5.24 (AVCC), U5.34 (VCC), U5.44 (AVCC), C12.1, C13.A (+), C14.2, R13.2 and 1 more in the pin evidence |
| 3 | D2 | U5.19 (PD1(SDA)) |
| 4 | D3 | U5.18 (PD0(SCL)) |
| 5 | D4 | U5.25 (PD4(ADC8)) |
| 6 | D5 | U5.31 (PC6) |
| 7 | D6 | U5.27 (PD7(ADC10)) |
| 8 | D7 | U5.1 (PE6) |
| 9 | D8 | U5.28 (PB4(ADC11)) |
| 10 | D9 | U5.29 (PB5(ADC12)) |
| 11 | D10 | U5.30 (PB6(ADC13)) |
| 12 | D11 | U5.12 (PB7) |
| 13 | D17 | R10.1, U5.8 (PB0(SS)) |
| 2 | GND | C4.1, C5.2, C7.2, C8.1, C11.1, D1.C, D2.C, D3.C, D5.C, D6.C, JP2.1, JP4.6 and 22 more in the pin evidence |
| 14 | SCK | JP4.3, U5.9 (PB1(SCK)) |

## JP2 · Analog and serial

Access A0-5, AREF, RXI/TXO, reset and MISO/MOSI at U5. SCK is on JP1. Also 3.3V and ground.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | JP1.1, JP4.2, R6.2, U4.1 (VDD), U5.14 (VCC), U5.24 (AVCC), U5.34 (VCC), U5.44 (AVCC), C12.1, C13.A (+), C14.2, R13.2 and 1 more in the pin evidence |
| 12 | A0 | U5.36 (PF7(ADC7)) |
| 11 | A1 | U5.37 (PF6(ADC6)) |
| 10 | A2 | U5.38 (PF5(ADC5)) |
| 9 | A3 | U5.39 (PF4(ADC4)) |
| 8 | A4 | U5.40 (PF1(ADC1)) |
| 7 | A5 | U5.41 (PF0(ADC0)) |
| 2 | AREF | C4.2, U5.42 (AREF) |
| 1 | GND | C4.1, C5.2, C7.2, C8.1, C11.1, D1.C, D2.C, D3.C, D5.C, D6.C, JP1.2, JP4.6 and 22 more in the pin evidence |
| 13 | MISO | JP4.1, U5.11 (PB3(MISO)) |
| 14 | MOSI | JP4.4, U5.10 (PB2(MOSI)) |
| 6 | RST | JP4.5, R6.1, S3.3 (2), U5.13 (~{RESET}) |
| 4 | RXI | U4.2 (DOUT), U5.20 (PD2(RX)) |
| 5 | TXO | R8.1, U5.21 (PD3(TX)) |

## U4 · XBee socket

U5 TXO feeds DIN via R8 and DOUT reaches RXI. CTS and SLEEP_RQ reach JP8/9. SJ1 links DIO3 and DTR.

[Highlight B33](functional_blocks.html#B33) · Physical role `connector/xbee`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | JP1.1, JP2.3, JP4.2, R6.2, U5.14 (VCC), U5.24 (AVCC), U5.34 (VCC), U5.44 (AVCC), C12.1, C13.A (+), C14.2, R13.2 and 1 more in the pin evidence |
| 15 | ASSOCIATE | R1.2 |
| 12 | CTS | JP8.1 |
| 10 | GND | C4.1, C5.2, C7.2, C8.1, C11.1, D1.C, D2.C, D3.C, D5.C, D6.C, JP1.2, JP2.1 and 22 more in the pin evidence |
| 6 | Net-(TP1-1) | R2.2, TP1.P$1 (1) |
| 13 | Net-(TP2-1) | R3.2, TP2.P$1 (1) |
| 3 | Net-(U4-DIN) | R8.2 |
| 17 | Net-(U4-DIO3) | SJ1.1 |
| 2 | RXI | JP2.4, U5.20 (PD2(RX)) |
| 9 | SLEEP_RQ | JP9.1 |
| 20 | unconnected-(U4-DIO0-Pad20) | — |
| 19 | unconnected-(U4-DIO1-Pad19) | — |
| 18 | unconnected-(U4-DIO2-Pad18) | — |
| 11 | unconnected-(U4-DIO4-Pad11) | — |
| 7 | unconnected-(U4-DIO11-Pad7) | — |
| 4 | unconnected-(U4-DIO12-Pad4) | — |
| 8 | unconnected-(U4-RES-Pad8) | — |
| 14 | unconnected-(U4-RES-Pad14) | — |
| 5 | unconnected-(U4-RESET-Pad5) | — |
| 16 | unconnected-(U4-RTS-Pad16) | — |

## JP4 · AVR programming

MISO, MOSI and SCK plus reset, 3.3V and ground reach ATmega32U4 U5 for in-system programming.

[Highlight B35](functional_blocks.html#B35) · Physical role `programming/debug_port`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | JP1.1, JP2.3, R6.2, U4.1 (VDD), U5.14 (VCC), U5.24 (AVCC), U5.34 (VCC), U5.44 (AVCC), C12.1, C13.A (+), C14.2, R13.2 and 1 more in the pin evidence |
| 6 | GND | C4.1, C5.2, C7.2, C8.1, C11.1, D1.C, D2.C, D3.C, D5.C, D6.C, JP1.2, JP2.1 and 22 more in the pin evidence |
| 1 | MISO | JP2.13, U5.11 (PB3(MISO)) |
| 4 | MOSI | JP2.14, U5.10 (PB2(MOSI)) |
| 5 | RST | JP2.6, R6.1, S3.3 (2), U5.13 (~{RESET}) |
| 3 | SCK | JP1.14, U5.9 (PB1(SCK)) |

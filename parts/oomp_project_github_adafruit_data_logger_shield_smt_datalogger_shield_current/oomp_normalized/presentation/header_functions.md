# SMT Datalogger Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U1 · Arduino logger buses

RTC_SCL and RTC_SDA serve the clock. MISO, MOSI, SCK and SD_CS serve the card.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5V | +5V | C5.1 (P$1), C6.1 (P$1), JP7.4, R1.1, R2.1, R5.1, U3.1 (IN), U3.3 (EN), U4.8 (VCC) |
| 3V | 3.3V | JP7.5 |
| GND | GND | B1.-, C5.2 (P$2), C6.2 (P$2), C7.2 (P$2), C8.2 (P$2), JP2.2, JP7.2, JP7.3, LED1.C, LED2.C, LED3.C, LED4.C and 9 more in the pin evidence |
| GND1 | GND | B1.-, C5.2 (P$2), C6.2 (P$2), C7.2 (P$2), C8.2 (P$2), JP2.2, JP7.2, JP7.3, LED1.C, LED2.C, LED3.C, LED4.C and 9 more in the pin evidence |
| GND2 | GND | B1.-, C5.2 (P$2), C6.2 (P$2), C7.2 (P$2), C8.2 (P$2), JP2.2, JP7.2, JP7.3, LED1.C, LED2.C, LED3.C, LED4.C and 9 more in the pin evidence |
| D12 | MISO | JP2.4, U$2.7 (DATA_OUT) |
| D11 | MOSI | JP2.5, U2.3 (1A) |
| AREF | Net-(JP2-Pad1) | JP2.1 |
| D9 | Net-(JP2-Pad7) | JP2.7 |
| D8 | Net-(JP2-Pad8) | JP2.8 |
| D0 | Net-(JP4-Pad1) | JP4.1 |
| D1 | Net-(JP4-Pad2) | JP4.2 |
| D2 | Net-(JP4-Pad3) | JP4.3 |
| D3 | Net-(JP4-Pad4) | JP4.4 |
| D4 | Net-(JP4-Pad5) | JP4.5 |
| D5 | Net-(JP4-Pad6) | JP4.6 |
| D6 | Net-(JP4-Pad7) | JP4.7 |
| D7 | Net-(JP4-Pad8) | JP4.8 |
| VIN | Net-(JP7-Pad1) | JP7.1 |
| A0 | Net-(JP9-Pad1) | JP9.1 |
| A1 | Net-(JP9-Pad2) | JP9.2 |
| A2 | Net-(JP9-Pad3) | JP9.3 |
| A3 | Net-(JP9-Pad4) | JP9.4 |
| RESET | RESET | JP7.6, RESET0.A (P), RESET0.A' (P1) |
| A5 | RTC_SCL | I2C0.1, JP9.6, R1.2, U4.6 (SCL) |
| SCL | RTC_SCL | I2C0.1, JP9.6, R1.2, U4.6 (SCL) |
| A4 | RTC_SDA | I2C0.2, JP9.5, R2.2, U4.5 (SDA) |
| SDA | RTC_SDA | I2C0.2, JP9.5, R2.2, U4.5 (SDA) |
| D13 | SCK | JP2.3, R6.2, U2.7 (3A) |
| D10 | SD_CS | JP2.6, JP3.1, R5.2, U2.9 (4A) |
| IOREF | unconnected-(U1-PadIOREF) | — |
| RESERVED | unconnected-(U1-PadRESERVED) | — |

## CN1 · Card and clock

SD_CD and SD_WP reach the socket. SQW comes from the RTC.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | +3V3 | C7.1 (P$1), C8.1 (P$1), R7.2, U$2.4 (VDD), U2.1 (VCC), U3.5 (OUT) |
| 1 | SD_CD | U$2.CD (CARD_DETECT) |
| 2 | SD_WP | U$2.WP (WRITE_PROTECT) |
| 3 | SQW | U4.7 (SQW/OUT) |

## JP4 · Digital I/O

Digital contacts D0–7 reach the host.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP4-Pad1) | U1.D0 |
| 2 | Net-(JP4-Pad2) | U1.D1 |
| 3 | Net-(JP4-Pad3) | U1.D2 |
| 4 | Net-(JP4-Pad4) | U1.D3 |
| 5 | Net-(JP4-Pad5) | U1.D4 |
| 6 | Net-(JP4-Pad6) | U1.D5 |
| 7 | Net-(JP4-Pad7) | U1.D6 |
| 8 | Net-(JP4-Pad8) | U1.D7 |

## JP3 · Select and LEDs

SD_CS and two LED resistor taps reach JP3.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | Net-(JP3-Pad2) | R4.1 |
| 3 | Net-(JP3-Pad3) | R3.2 |
| 1 | SD_CS | JP2.6, R5.2, U1.D10, U2.9 (4A) |

## JP7 · Power and control

Host power and reset row.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | +5V | C5.1 (P$1), C6.1 (P$1), R1.1, R2.1, R5.1, U1.5V, U3.1 (IN), U3.3 (EN), U4.8 (VCC) |
| 5 | 3.3V | U1.3V |
| 2 | GND | B1.-, C5.2 (P$2), C6.2 (P$2), C7.2 (P$2), C8.2 (P$2), JP2.2, LED1.C, LED2.C, LED3.C, LED4.C, RESET0.B (S), RESET0.B' (S1) and 10 more in the pin evidence |
| 3 | GND | B1.-, C5.2 (P$2), C6.2 (P$2), C7.2 (P$2), C8.2 (P$2), JP2.2, LED1.C, LED2.C, LED3.C, LED4.C, RESET0.B (S), RESET0.B' (S1) and 10 more in the pin evidence |
| 1 | Net-(JP7-Pad1) | U1.VIN |
| 6 | RESET | RESET0.A (P), RESET0.A' (P1), U1.RESET (/RESET) |

## JP9 · RTC bus row

RTC_SCL and RTC_SDA share the Arduino A pin row.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP9-Pad1) | U1.A0 |
| 2 | Net-(JP9-Pad2) | U1.A1 |
| 3 | Net-(JP9-Pad3) | U1.A2 |
| 4 | Net-(JP9-Pad4) | U1.A3 |
| 6 | RTC_SCL | I2C0.1, R1.2, U1.A5 (A5/SCL), U1.SCL, U4.6 (SCL) |
| 5 | RTC_SDA | I2C0.2, R2.2, U1.A4 (A4/SDA), U1.SDA, U4.5 (SDA) |

## JP2 · Card SPI row

SCK, MOSI and SD_CS reach the buffer. MISO returns from the card.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | B1.-, C5.2 (P$2), C6.2 (P$2), C7.2 (P$2), C8.2 (P$2), JP7.2, JP7.3, LED1.C, LED2.C, LED3.C, LED4.C, RESET0.B (S) and 11 more in the pin evidence |
| 4 | MISO | U$2.7 (DATA_OUT), U1.D12 |
| 5 | MOSI | U1.D11, U2.3 (1A) |
| 1 | Net-(JP2-Pad1) | U1.AREF |
| 7 | Net-(JP2-Pad7) | U1.D9 |
| 8 | Net-(JP2-Pad8) | U1.D8 |
| 3 | SCK | R6.2, U1.D13, U2.7 (3A) |
| 6 | SD_CS | JP3.1, R5.2, U1.D10, U2.9 (4A) |

## I2C0 · I²C access

RTC_SCL and RTC_SDA reach the DS1307.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | RTC_SCL | JP9.6, R1.2, U1.A5 (A5/SCL), U1.SCL, U4.6 (SCL) |
| 2 | RTC_SDA | JP9.5, R2.2, U1.A4 (A4/SDA), U1.SDA, U4.5 (SDA) |

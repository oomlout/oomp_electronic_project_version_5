# Datalogger Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** split or absent net Net-(JP2-Pad8) at JP4.8 · split or absent net Net-(JP2-Pad8) at U$1.D7 · terminal difference Net-(JP2-Pad8) [('JP4', '8'), ('U$1', 'D7')] · unmapped nets ['N$101'] · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. · Binary Eagle originals unavailable as XML. Export merges D7 and D8 while converted copper separates them.

## U$1 · Arduino logger buses

RTC_SCL and RTC_SDA serve the clock. MISO, MOSI, SCK and SD_CS serve the card.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5V | +5V | C1.+, C2.1, IC1.2 (IN), IC2.8 (VCC), ICSP0.2, JP7.4, R1.1, R2.1, R5.1 |
| 3V | 3.3V | JP7.5, JP12.2 |
| GND | GND | BAT0.-, C1.-, C2.2, C3.2, C4.-, IC1.1 (GND), IC2.4 (GND), IC3.1 (OE), IC3.10 (OE), IC3.4 (OE), IC3.7 (GND), ICSP0.6 and 11 more in the pin evidence |
| GND1 | GND | BAT0.-, C1.-, C2.2, C3.2, C4.-, IC1.1 (GND), IC2.4 (GND), IC3.1 (OE), IC3.10 (OE), IC3.4 (OE), IC3.7 (GND), ICSP0.6 and 11 more in the pin evidence |
| GND2 | GND | BAT0.-, C1.-, C2.2, C3.2, C4.-, IC1.1 (GND), IC2.4 (GND), IC3.1 (OE), IC3.10 (OE), IC3.4 (OE), IC3.7 (GND), ICSP0.6 and 11 more in the pin evidence |
| D12 | MISO | ICSP0.1, JP1.1, JP2.4, U$2.7 (DATA_OUT) |
| D11 | MOSI | IC3.5 (I), ICSP0.4, JP1.2, JP2.5 |
| AREF | Net-(JP2-Pad1) | JP2.1 |
| D9 | Net-(JP2-Pad7) | JP2.7 |
| D7 | Net-(JP2-Pad8) | JP2.8, JP4.8 |
| D8 | Net-(JP2-Pad8) | JP2.8, JP4.8 |
| D0 | Net-(JP4-Pad1) | JP4.1 |
| D1 | Net-(JP4-Pad2) | JP4.2 |
| D2 | Net-(JP4-Pad3) | JP4.3 |
| D3 | Net-(JP4-Pad4) | JP4.4 |
| D4 | Net-(JP4-Pad5) | JP4.5 |
| D5 | Net-(JP4-Pad6) | JP4.6 |
| D6 | Net-(JP4-Pad7) | JP4.7 |
| VIN | Net-(JP7-Pad1) | JP7.1 |
| A0 | Net-(JP9-Pad1) | JP9.1 |
| A1 | Net-(JP9-Pad2) | JP9.2 |
| A2 | Net-(JP9-Pad3) | JP9.3 |
| A3 | Net-(JP9-Pad4) | JP9.4 |
| RESET | RESET | ICSP0.5, JP7.6, RESET0.3 (P), RESET0.4 (P1) |
| A5 | RTC_SCL | I2C0.1, IC2.6 (SCL), JP9.6, R1.2 |
| A4 | RTC_SDA | I2C0.2, IC2.5 (SDA), JP9.5, R2.2 |
| D13 | SCK | IC3.2 (I), ICSP0.3, JP1.4, JP2.3 |
| D10 | SD_CS | IC3.9 (I), JP1.3, JP2.6, R5.2 |

## JP4 · Digital I/O

JP4.8 reaches D7 on N$101. JP2.8 reaches D8 on N$111. Only the schematic export joins them.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | Net-(JP2-Pad8) | JP2.8, U$1.D7, U$1.D8 |
| 1 | Net-(JP4-Pad1) | U$1.D0 |
| 2 | Net-(JP4-Pad2) | U$1.D1 |
| 3 | Net-(JP4-Pad3) | U$1.D2 |
| 4 | Net-(JP4-Pad4) | U$1.D3 |
| 5 | Net-(JP4-Pad5) | U$1.D4 |
| 6 | Net-(JP4-Pad6) | U$1.D5 |
| 7 | Net-(JP4-Pad7) | U$1.D6 |

## JP14 · Card and clock

SD_CD and SD_WP reach the socket. SQW comes from the RTC.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | +3V3 | C3.1, C4.+, IC1.3 (OUT), IC3.12 (I), IC3.13 (OE), IC3.14 (VCC), JP12.1, U$2.4 (VDD) |
| 1 | SD_CD | U$2.CD (CARD_DETECT) |
| 2 | SD_WP | U$2.WP (WRITE_PROTECT) |
| 3 | SQW | IC2.7 (SQW/OUT) |

## JP7 · Power and control

Host power and reset row.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | +5V | C1.+, C2.1, IC1.2 (IN), IC2.8 (VCC), ICSP0.2, R1.1, R2.1, R5.1, U$1.5V |
| 5 | 3.3V | JP12.2, U$1.3V |
| 2 | GND | BAT0.-, C1.-, C2.2, C3.2, C4.-, IC1.1 (GND), IC2.4 (GND), IC3.1 (OE), IC3.10 (OE), IC3.4 (OE), IC3.7 (GND), ICSP0.6 and 12 more in the pin evidence |
| 3 | GND | BAT0.-, C1.-, C2.2, C3.2, C4.-, IC1.1 (GND), IC2.4 (GND), IC3.1 (OE), IC3.10 (OE), IC3.4 (OE), IC3.7 (GND), ICSP0.6 and 12 more in the pin evidence |
| 1 | Net-(JP7-Pad1) | U$1.VIN |
| 6 | RESET | ICSP0.5, RESET0.3 (P), RESET0.4 (P1), U$1.RESET (/RESET) |

## JP9 · RTC bus row

RTC_SCL and RTC_SDA share the Arduino A pin row.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP9-Pad1) | U$1.A0 |
| 2 | Net-(JP9-Pad2) | U$1.A1 |
| 3 | Net-(JP9-Pad3) | U$1.A2 |
| 4 | Net-(JP9-Pad4) | U$1.A3 |
| 6 | RTC_SCL | I2C0.1, IC2.6 (SCL), R1.2, U$1.A5 |
| 5 | RTC_SDA | I2C0.2, IC2.5 (SDA), R2.2, U$1.A4 |

## JP2 · Card SPI row

SCK, MOSI and SD_CS reach the buffer. MISO returns from the card. Check D8 on pin 8.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | BAT0.-, C1.-, C2.2, C3.2, C4.-, IC1.1 (GND), IC2.4 (GND), IC3.1 (OE), IC3.10 (OE), IC3.4 (OE), IC3.7 (GND), ICSP0.6 and 13 more in the pin evidence |
| 4 | MISO | ICSP0.1, JP1.1, U$1.D12, U$2.7 (DATA_OUT) |
| 5 | MOSI | IC3.5 (I), ICSP0.4, JP1.2, U$1.D11 |
| 1 | Net-(JP2-Pad1) | U$1.AREF |
| 7 | Net-(JP2-Pad7) | U$1.D9 |
| 8 | Net-(JP2-Pad8) | JP4.8, U$1.D7, U$1.D8 |
| 3 | SCK | IC3.2 (I), ICSP0.3, JP1.4, U$1.D13 |
| 6 | SD_CS | IC3.9 (I), JP1.3, R5.2, U$1.D10 |

## JP11 · Indicator taps

Both contacts reach separate LED resistors.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP11-Pad1) | R4.1 |
| 2 | Net-(JP11-Pad2) | R3.2 |

## I2C0 · I²C access

RTC_SCL and RTC_SDA reach the DS1307.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | RTC_SCL | IC2.6 (SCL), JP9.6, R1.2, U$1.A5 |
| 2 | RTC_SDA | IC2.5 (SDA), JP9.5, R2.2, U$1.A4 |

## JP1 · SPI and control

SCK, MOSI, MISO and SD_CS share the card bus.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | MISO | ICSP0.1, JP2.4, U$1.D12, U$2.7 (DATA_OUT) |
| 2 | MOSI | IC3.5 (I), ICSP0.4, JP2.5, U$1.D11 |
| 4 | SCK | IC3.2 (I), ICSP0.3, JP2.3, U$1.D13 |
| 3 | SD_CS | IC3.9 (I), JP2.6, R5.2, U$1.D10 |

## ICSP0 · Serial programming

MISO, MOSI and SCK share the programming rows with reset, supply and ground.

[Highlight B21](functional_blocks.html#B21) · Physical role `programming/debug_port`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | +5V | C1.+, C2.1, IC1.2 (IN), IC2.8 (VCC), JP7.4, R1.1, R2.1, R5.1, U$1.5V |
| 6 | GND | BAT0.-, C1.-, C2.2, C3.2, C4.-, IC1.1 (GND), IC2.4 (GND), IC3.1 (OE), IC3.10 (OE), IC3.4 (OE), IC3.7 (GND), JP2.2 and 13 more in the pin evidence |
| 1 | MISO | JP1.1, JP2.4, U$1.D12, U$2.7 (DATA_OUT) |
| 4 | MOSI | IC3.5 (I), JP1.2, JP2.5, U$1.D11 |
| 5 | RESET | JP7.6, RESET0.3 (P), RESET0.4 (P1), U$1.RESET (/RESET) |
| 3 | SCK | IC3.2 (I), JP1.4, JP2.3, U$1.D13 |

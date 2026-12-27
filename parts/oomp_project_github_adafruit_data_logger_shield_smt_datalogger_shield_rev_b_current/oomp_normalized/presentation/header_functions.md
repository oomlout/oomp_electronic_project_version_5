# SMT Datalogger Shield Rev B · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## M1 · Arduino logger buses

SCL and SDA serve the clock. MISO, MOSI and SCK share the rows with D10 to D13.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5V | +5V | C5.1, C6.1, JP7.4, SJ7.1, U3.1 (IN), U3.3 (EN) |
| 5V_ICSP | +5V | C5.1, C6.1, JP7.4, SJ7.1, U3.1 (IN), U3.3 (EN) |
| A4 | A4 | JP9.5, SJ1.2 |
| A5 | A5 | JP9.6, SJ2.2 |
| D10 | D10 | JP1.3, SJ6.1 |
| D11 | D11 | JP1.4, SJ5.1 |
| D12 | D12 | JP1.5, SJ4.1 |
| D13 | D13 | JP1.6, SJ3.1 |
| GND | GND | B1.-, C5.2, C6.2, C7.2, C8.2, IC1.4 (VSS), JP1.7, JP7.2, JP7.3, LED1.C, LED2.C, LED3.C and 9 more in the pin evidence |
| GND@1 | GND | B1.-, C5.2, C6.2, C7.2, C8.2, IC1.4 (VSS), JP1.7, JP7.2, JP7.3, LED1.C, LED2.C, LED3.C and 9 more in the pin evidence |
| GND@2 | GND | B1.-, C5.2, C6.2, C7.2, C8.2, IC1.4 (VSS), JP1.7, JP7.2, JP7.3, LED1.C, LED2.C, LED3.C and 9 more in the pin evidence |
| GND@3 | GND | B1.-, C5.2, C6.2, C7.2, C8.2, IC1.4 (VSS), JP1.7, JP7.2, JP7.3, LED1.C, LED2.C, LED3.C and 9 more in the pin evidence |
| MISO | MISO | SJ4.2, U$2.7 (DATA_OUT) |
| MOSI | MOSI | SJ5.2, U2.3 (1A) |
| D8 | Net-(JP1-Pad1) | JP1.1 |
| D9 | Net-(JP1-Pad2) | JP1.2 |
| AREF | Net-(JP1-Pad8) | JP1.8 |
| D0 | Net-(JP4-Pad1) | JP4.1 |
| D1 | Net-(JP4-Pad2) | JP4.2 |
| D2 | Net-(JP4-Pad3) | JP4.3 |
| D3 | Net-(JP4-Pad4) | JP4.4 |
| D4 | Net-(JP4-Pad5) | JP4.5 |
| D5 | Net-(JP4-Pad6) | JP4.6 |
| D6 | Net-(JP4-Pad7) | JP4.7 |
| D7 | Net-(JP4-Pad8) | JP4.8 |
| VIN | Net-(JP7-Pad1) | JP7.1 |
| 3V | Net-(JP7-Pad5) | JP7.5 |
| A0 | Net-(JP9-Pad1) | JP9.1 |
| A1 | Net-(JP9-Pad2) | JP9.2 |
| A2 | Net-(JP9-Pad3) | JP9.3 |
| A3 | Net-(JP9-Pad4) | JP9.4 |
| RESET | RESET | JP7.6, RESET0.A (P), RESET0.A' (P1) |
| RESET_ICSP | RESET | JP7.6, RESET0.A (P), RESET0.A' (P1) |
| SCK | SCK | R6.2, SJ3.2, U2.7 (3A) |
| SCL | SCL | IC1.6 (SCL), JP1.10, R1.2, SJ2.1 |
| SDA | SDA | IC1.5 (SDA), JP1.9, R2.2, SJ1.1 |
| IOREF | unconnected-(M1-PadIOREF) | — |
| RESERVED | unconnected-(M1-PadRESERVED) | — |

## CN1 · Card and clock

SD_CD and SD_WP reach the socket. SQW comes from the RTC.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | +3V3 | C7.1, C8.1, R7.2, SJ7.3, U$2.4 (VDD), U2.1 (VCC), U3.5 (OUT) |
| 1 | SD_CD | U$2.CD (CARD_DETECT) |
| 2 | SD_WP | U$2.WP (WRITE_PROTECT) |
| 3 | SQW | IC1.7 (~{INT1/CLK}) |

## JP4 · Digital I/O

Digital contacts D0–7 reach the host.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP4-Pad1) | M1.D0 |
| 2 | Net-(JP4-Pad2) | M1.D1 |
| 3 | Net-(JP4-Pad3) | M1.D2 |
| 4 | Net-(JP4-Pad4) | M1.D3 |
| 5 | Net-(JP4-Pad5) | M1.D4 |
| 6 | Net-(JP4-Pad6) | M1.D5 |
| 7 | Net-(JP4-Pad7) | M1.D6 |
| 8 | Net-(JP4-Pad8) | M1.D7 |

## JP1 · Host buses

SCL/SDA and D10–13. Verify SJ3–6 for the card bus.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D10 | M1.D10, SJ6.1 |
| 4 | D11 | M1.D11, SJ5.1 |
| 5 | D12 | M1.D12, SJ4.1 |
| 6 | D13 | M1.D13, SJ3.1 |
| 7 | GND | B1.-, C5.2, C6.2, C7.2, C8.2, IC1.4 (VSS), JP7.2, JP7.3, LED1.C, LED2.C, LED3.C, LED4.C and 12 more in the pin evidence |
| 1 | Net-(JP1-Pad1) | M1.D8 |
| 2 | Net-(JP1-Pad2) | M1.D9 |
| 8 | Net-(JP1-Pad8) | M1.AREF |
| 10 | SCL | IC1.6 (SCL), M1.SCL, R1.2, SJ2.1 |
| 9 | SDA | IC1.5 (SDA), M1.SDA, R2.2, SJ1.1 |

## JP5 · Card select

SD_CS reaches SJ6 and the buffer.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SD_CS | R5.2, SJ6.2, U2.9 (4A) |

## JP2 · LED contacts

Two independent indicator resistor taps.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(JP2-Pad1) | R4.1 |
| 2 | Net-(JP2-Pad2) | R3.2 |

## JP7 · Power and control

Host power and reset row.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | +5V | C5.1, C6.1, M1.5V, M1.5V_ICSP (5V), SJ7.1, U3.1 (IN), U3.3 (EN) |
| 2 | GND | B1.-, C5.2, C6.2, C7.2, C8.2, IC1.4 (VSS), JP1.7, LED1.C, LED2.C, LED3.C, LED4.C, M1.GND and 11 more in the pin evidence |
| 3 | GND | B1.-, C5.2, C6.2, C7.2, C8.2, IC1.4 (VSS), JP1.7, LED1.C, LED2.C, LED3.C, LED4.C, M1.GND and 11 more in the pin evidence |
| 1 | Net-(JP7-Pad1) | M1.VIN |
| 5 | Net-(JP7-Pad5) | M1.3V |
| 6 | RESET | M1.RESET (/RESET), M1.RESET_ICSP (RST), RESET0.A (P), RESET0.A' (P1) |

## JP9 · Analog row and RTC

SJ1 and SJ2 can link A4 and A5 to SDA and SCL.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | A4 | M1.A4 (A4/SDA), SJ1.2 |
| 6 | A5 | M1.A5 (A5/SCL), SJ2.2 |
| 1 | Net-(JP9-Pad1) | M1.A0 |
| 2 | Net-(JP9-Pad2) | M1.A1 |
| 3 | Net-(JP9-Pad3) | M1.A2 |
| 4 | Net-(JP9-Pad4) | M1.A3 |

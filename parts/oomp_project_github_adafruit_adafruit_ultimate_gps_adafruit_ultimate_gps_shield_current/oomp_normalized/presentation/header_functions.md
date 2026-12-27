# Adafruit Ultimate GPS Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Arduino power

Parallels the Arduino supplies and reset. Pin 1 goes to RESERVED.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | +5V | C3.1, M1.5V, U2.1 (IN), U2.3 (EN) |
| 6 | GND | B1.-, C1.2, C2.2, C3.2, CN2.6 (GND), CN2.MT1 (GND), CN2.MT2 (GND), LED4.C, LED5.C, M1.GND, M1.GND@1 (GND), M1.GND@2 (GND) and 13 more in the pin evidence |
| 7 | GND | B1.-, C1.2, C2.2, C3.2, CN2.6 (GND), CN2.MT1 (GND), CN2.MT2 (GND), LED4.C, LED5.C, M1.GND, M1.GND@1 (GND), M1.GND@2 (GND) and 13 more in the pin evidence |
| 2 | IOREF | M1.IOREF |
| 4 | 3V | M1.3V |
| 8 | VIN | M1.VIN |
| 3 | RESET | M1.RESET (/RESET), M1.RESET_ICSP (RST), RESET0.A (P), RESET0.A' (P1) |
| 1 | NC | M1.RESERVED |

## U$9 · Digital and bus

SCL and SDA parallel M1. D11 to D13 differ from the ICSP nets. SD_CS reaches the card path.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | AREF | M1.AREF |
| 10 | D8 | JP6.2, M1.D8, SW1.S1 (S) |
| 9 | D9 | M1.D9 |
| 7 | D11 | M1.D11, SJ3.2 |
| 6 | D12 | M1.D12, SJ2.2 |
| 5 | D13 | M1.D13, SJ1.2 |
| 4 | GND | B1.-, C1.2, C2.2, C3.2, CN2.6 (GND), CN2.MT1 (GND), CN2.MT2 (GND), JP1.6, JP1.7, LED4.C, LED5.C, M1.GND and 14 more in the pin evidence |
| 1 | SCL | M1.SCL |
| 2 | SDA | M1.SDA |
| 8 | SD_CS | JP6.4, M1.D10, R5.2, U4.7 (3A) |

## JP6 · Timing and SD

1PPS from U1 shares this row with D7, D8, SD_CD and SD_CS.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 1PPS | U1.P$13 (1PPS) |
| 6 | 3.3V | C2.1, CN2.4 (SD_VDD), FB1.1 (P$1), R5.1, R10.2, U2.5 (OUT), U4.1 (VCC) |
| 1 | D7 | JP4.8, M1.D7, SW1.S2 (S) |
| 2 | D8 | M1.D8, SW1.S1 (S), U$9.10 |
| 5 | SD_CD | CN2.CD1 (CARD_DETECT) |
| 4 | SD_CS | M1.D10, R5.2, U$9.8, U4.7 (3A) |

## JP9 · Analog fanout

A0 to A5 are host extensions. A4/SDA and A5/SCL labels alone do not join dedicated SDA and SCL.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | M1.A0 |
| 2 | A1 | M1.A1 |
| 3 | A2 | M1.A2 |
| 4 | A3 | M1.A3 |
| 5 | A4 | M1.A4 (A4/SDA) |
| 6 | A5 | M1.A5 (A5/SCL) |

## JP4 · Digital fanout

D0 to D7 reach the Arduino header. Check serial selection.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | D0 | M1.D0, SW1.O2 (O) |
| 2 | D1 | M1.D1, SW1.O1 (O) |
| 3 | D2 | M1.D2 |
| 4 | D3 | M1.D3 |
| 5 | D4 | M1.D4 |
| 6 | D5 | M1.D5 |
| 7 | D6 | M1.D6 |
| 8 | D7 | JP6.1, M1.D7, SW1.S2 (S) |

## M1 · Arduino host

SPI at ICSP is separate from D11 to D13. Check SD links. Dedicated SDA and SCL differ from A4 and A5 nets.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5V | +5V | C3.1, JP1.5, U2.1 (IN), U2.3 (EN) |
| AREF | AREF | U$9.3 |
| D0 | D0 | JP4.1, SW1.O2 (O) |
| D1 | D1 | JP4.2, SW1.O1 (O) |
| D2 | D2 | JP4.3 |
| D3 | D3 | JP4.4 |
| D4 | D4 | JP4.5 |
| D5 | D5 | JP4.6 |
| D6 | D6 | JP4.7 |
| D7 | D7 | JP4.8, JP6.1, SW1.S2 (S) |
| D8 | D8 | JP6.2, SW1.S1 (S), U$9.10 |
| D9 | D9 | U$9.9 |
| D11 | D11 | SJ3.2, U$9.7 |
| D12 | D12 | SJ2.2, U$9.6 |
| D13 | D13 | SJ1.2, U$9.5 |
| GND | GND | B1.-, C1.2, C2.2, C3.2, CN2.6 (GND), CN2.MT1 (GND), CN2.MT2 (GND), JP1.6, JP1.7, LED4.C, LED5.C, R1.1 and 11 more in the pin evidence |
| GND@1 | GND | B1.-, C1.2, C2.2, C3.2, CN2.6 (GND), CN2.MT1 (GND), CN2.MT2 (GND), JP1.6, JP1.7, LED4.C, LED5.C, R1.1 and 11 more in the pin evidence |
| GND@2 | GND | B1.-, C1.2, C2.2, C3.2, CN2.6 (GND), CN2.MT1 (GND), CN2.MT2 (GND), JP1.6, JP1.7, LED4.C, LED5.C, R1.1 and 11 more in the pin evidence |
| GND@3 | GND | B1.-, C1.2, C2.2, C3.2, CN2.6 (GND), CN2.MT1 (GND), CN2.MT2 (GND), JP1.6, JP1.7, LED4.C, LED5.C, R1.1 and 11 more in the pin evidence |
| MISO | MISO | CN2.7 (DATA_OUT), SJ2.1 |
| MOSI | MOSI | SJ3.1, U4.5 (2A) |
| IOREF | IOREF | JP1.2 |
| 3V | 3V | JP1.4 |
| VIN | VIN | JP1.8 |
| A0 | A0 | JP9.1 |
| A1 | A1 | JP9.2 |
| A2 | A2 | JP9.3 |
| A3 | A3 | JP9.4 |
| A4 | A4 | JP9.5 |
| A5 | A5 | JP9.6 |
| RESET | RESET | JP1.3, RESET0.A (P), RESET0.A' (P1) |
| RESET_ICSP | RESET | JP1.3, RESET0.A (P), RESET0.A' (P1) |
| SCK | SCK | R9.2, SJ1.1, U4.3 (1A) |
| SCL | SCL | U$9.1 |
| SDA | SDA | U$9.2 |
| D10 | SD_CS | JP6.4, R5.2, U$9.8, U4.7 (3A) |
| 5V_ICSP | unconnected-(M1-5V-Pad5V_ICSP) | — |
| RESERVED | NC | JP1.1 |

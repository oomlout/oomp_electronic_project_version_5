# Adafruit GPS Logger Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U3 · Arduino GPS and storage

SW1 routes GPS serial. MISO, MOSI and SCK serve the card alongside SD_CS.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5V | +5V | C3.1 (P$1), JP1.5, R5.1, U2.1 (IN), U2.3 (EN) |
| GND | GND | B1.-, C1.2 (P$2), C2.2 (P$2), C3.2 (P$2), CN2.6 (GND), CN2.MT1 (GND), CN2.MT2 (GND), JP1.6, JP1.7, LED4.C, LED5.C, R1.1 and 11 more in the pin evidence |
| GND1 | GND | B1.-, C1.2 (P$2), C2.2 (P$2), C3.2 (P$2), CN2.6 (GND), CN2.MT1 (GND), CN2.MT2 (GND), JP1.6, JP1.7, LED4.C, LED5.C, R1.1 and 11 more in the pin evidence |
| GND2 | GND | B1.-, C1.2 (P$2), C2.2 (P$2), C3.2 (P$2), CN2.6 (GND), CN2.MT1 (GND), CN2.MT2 (GND), JP1.6, JP1.7, LED4.C, LED5.C, R1.1 and 11 more in the pin evidence |
| D12 | MISO | CN2.7 (DATA_OUT), U$9.6 |
| D11 | MOSI | U$9.7, U4.5 (2A) |
| D7 | N$11 | JP4.8, JP6.1, SW1.S2 (S) |
| D8 | N$13 | JP6.2, SW1.S1 (S), U$9.10 |
| IOREF | N$5 | JP1.2 |
| 3V | N$6 | JP1.4 |
| VIN | N$15 | JP1.8 |
| D2 | N$89 | JP4.3 |
| D3 | N$90 | JP4.4 |
| D4 | N$98 | JP4.5 |
| D5 | N$99 | JP4.6 |
| D6 | N$100 | JP4.7 |
| A0 | N$154 | JP9.1 |
| A1 | N$164 | JP9.2 |
| A2 | N$181 | JP9.3 |
| A3 | N$182 | JP9.4 |
| D1 | N$14 | JP4.2, SW1.O1 (O) |
| D0 | N$201 | JP4.1, SW1.O2 (O) |
| SCL | N$7 | U$9.1 |
| SDA | N$12 | U$9.2 |
| AREF | N$108 | U$9.3 |
| D9 | N$110 | U$9.9 |
| A4 | N$10 | JP9.5 |
| A5 | N$9 | JP9.6 |
| RESET | RESET | JP1.3, RESET0.A (P), RESET0.A' (P1) |
| D13 | SCK | R9.2, U$9.5, U4.3 (1A) |
| D10 | SD_CS | JP6.4, R5.2, U$9.8, U4.7 (3A) |
| RESERVED | N$3 | JP1.1 |

## JP1 · Power and control

Host supply and reset reach the Arduino contacts.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | +5V | C3.1 (P$1), R5.1, U2.1 (IN), U2.3 (EN), U3.5V |
| 6 | GND | B1.-, C1.2 (P$2), C2.2 (P$2), C3.2 (P$2), CN2.6 (GND), CN2.MT1 (GND), CN2.MT2 (GND), LED4.C, LED5.C, R1.1, RESET0.B (S), RESET0.B' (S1) and 12 more in the pin evidence |
| 7 | GND | B1.-, C1.2 (P$2), C2.2 (P$2), C3.2 (P$2), CN2.6 (GND), CN2.MT1 (GND), CN2.MT2 (GND), LED4.C, LED5.C, R1.1, RESET0.B (S), RESET0.B' (S1) and 12 more in the pin evidence |
| 2 | N$5 | U3.IOREF |
| 4 | N$6 | U3.3V |
| 8 | N$15 | U3.VIN |
| 3 | RESET | RESET0.A (P), RESET0.A' (P1), U3.RESET (/RESET) |
| 1 | N$3 | U3.RESERVED |

## JP4 · Digital I/O

Digital row includes the selectable GPS serial contacts on SW1.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | N$11 | JP6.1, SW1.S2 (S), U3.D7 |
| 3 | N$89 | U3.D2 |
| 4 | N$90 | U3.D3 |
| 5 | N$98 | U3.D4 |
| 6 | N$99 | U3.D5 |
| 7 | N$100 | U3.D6 |
| 2 | N$14 | SW1.O1 (O), U3.D1 |
| 1 | N$201 | SW1.O2 (O), U3.D0 |

## U$9 · SPI and control

SCK, MOSI, MISO and SD_CS share the host row.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | B1.-, C1.2 (P$2), C2.2 (P$2), C3.2 (P$2), CN2.6 (GND), CN2.MT1 (GND), CN2.MT2 (GND), JP1.6, JP1.7, LED4.C, LED5.C, R1.1 and 13 more in the pin evidence |
| 6 | MISO | CN2.7 (DATA_OUT), U3.D12 |
| 7 | MOSI | U3.D11, U4.5 (2A) |
| 10 | N$13 | JP6.2, SW1.S1 (S), U3.D8 |
| 1 | N$7 | U3.SCL |
| 2 | N$12 | U3.SDA |
| 3 | N$108 | U3.AREF |
| 9 | N$110 | U3.D9 |
| 5 | SCK | R9.2, U3.D13, U4.3 (1A) |
| 8 | SD_CS | JP6.4, R5.2, U3.D10, U4.7 (3A) |

## JP6 · Control contacts

SD_CD and SD_CS accompany SW1 taps and 3.3V.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | 3.3V | C2.1 (P$1), CN2.4 (SD_VDD), FB1.1 (P$1), R10.2, U2.5 (OUT), U4.1 (VCC) |
| 1 | N$11 | JP4.8, SW1.S2 (S), U3.D7 |
| 2 | N$13 | SW1.S1 (S), U$9.10, U3.D8 |
| 5 | SD_CD | CN2.CD1 (CARD_DETECT) |
| 4 | SD_CS | R5.2, U$9.8, U3.D10, U4.7 (3A) |
| 3 | 1PPS | U1.P$13 (1PPS) |

## JP9 · Host breakout

A0–5 reach the host. Check the shared pin labels before bus use.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | N$154 | U3.A0 |
| 2 | N$164 | U3.A1 |
| 3 | N$181 | U3.A2 |
| 4 | N$182 | U3.A3 |
| 5 | N$10 | U3.A4 (A4/SDA) |
| 6 | N$9 | U3.A5 (A5/SCL) |

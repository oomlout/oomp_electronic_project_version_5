# Adafruit CC3000 shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U$36 · Arduino radio and card bus

SPI clock and data accompany radio and card selects, SPI_IRQ_3V and VBAT_EN_5V.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5V | +5V | FB1.1 (P$1), JP5.4 |
| GND | GND | C4.2, C5.2, C6.2, C7.2, C8.2, CN2.6 (GND), CN2.MT1 (GND), CN2.MT2 (GND), IC1.3 (GND), JP2.3, JP3.4, JP5.2 and 36 more in the pin evidence |
| GND@1 | GND | C4.2, C5.2, C6.2, C7.2, C8.2, CN2.6 (GND), CN2.MT1 (GND), CN2.MT2 (GND), IC1.3 (GND), JP2.3, JP3.4, JP5.2 and 36 more in the pin evidence |
| GND@2 | GND | C4.2, C5.2, C6.2, C7.2, C8.2, CN2.6 (GND), CN2.MT1 (GND), CN2.MT2 (GND), IC1.3 (GND), JP2.3, JP3.4, JP5.2 and 36 more in the pin evidence |
| GND@3 | GND | C4.2, C5.2, C6.2, C7.2, C8.2, CN2.6 (GND), CN2.MT1 (GND), CN2.MT2 (GND), IC1.3 (GND), JP2.3, JP3.4, JP5.2 and 36 more in the pin evidence |
| SCL | N$7 | JP3.1 |
| SDA | N$8 | JP3.2 |
| AREF | N$10 | JP3.3 |
| D9 | N$16 | JP3.9 |
| D8 | N$17 | JP3.10 |
| D7 | N$18 | JP4.1 |
| D6 | N$19 | JP4.2 |
| D2 | N$23 | JP4.6 |
| D1 | N$24 | JP4.7 |
| D0 | N$25 | JP4.8 |
| VIN | N$26 | JP5.1 |
| 3V | N$27 | JP5.5 |
| IOREF | N$29 | JP5.7 |
| A3 | N$33 | JP6.3 |
| A2 | N$34 | JP6.4 |
| A1 | N$35 | JP6.5 |
| A0 | N$36 | JP6.6 |
| MOSI | N$161 | SJ2.1 |
| MISO | N$164 | SJ3.1 |
| SCK | N$163 | SJ4.1 |
| RESET | N$11 | JP5.6, SW1.B (S), SW1.B' (S1) |
| A4 | N$32 | JP6.2 |
| A5 | N$31 | JP6.1 |
| D4 | SD_CS_5V | JP1.8, JP4.4, U3.5 (2A) |
| D13 | SPI_CLK_5V | JP1.2, JP3.5, SJ4.2, U3.9 (4A) |
| D10 | SPI_CS_5V | JP1.5, JP3.8, R3.2, U3.14 (6A) |
| D3 | SPI_IRQ_3V | JP1.7, JP4.5, U1.14 (SPI_IRQ) |
| D12 | SPI_MISO_3V | CN2.7 (DATA_OUT), IC1.4 (Y), JP1.3, JP3.6, SJ3.2 |
| D11 | SPI_MOSI_5V | JP1.4, JP3.7, SJ2.2, U3.11 (5A) |
| D5 | VBAT_EN_5V | JP1.6, JP4.3, R2.2, U3.7 (3A) |
| 5V_ICSP | unconnected-(U$36-5V-Pad5V_ICSP) | — |
| RESERVED | N$30 | JP5.8 |
| RESET_ICSP | unconnected-(U$36-RST-PadRESET_ICSP) | — |

## JP3 · SPI and control

SPI clock, MOSI, MISO and CS reach the radio branch.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C4.2, C5.2, C6.2, C7.2, C8.2, CN2.6 (GND), CN2.MT1 (GND), CN2.MT2 (GND), IC1.3 (GND), JP2.3, JP5.2, JP5.3 and 39 more in the pin evidence |
| 1 | N$7 | U$36.SCL |
| 2 | N$8 | U$36.SDA |
| 3 | N$10 | U$36.AREF |
| 9 | N$16 | U$36.D9 |
| 10 | N$17 | U$36.D8 |
| 5 | SPI_CLK_5V | JP1.2, SJ4.2, U$36.D13, U3.9 (4A) |
| 8 | SPI_CS_5V | JP1.5, R3.2, U$36.D10, U3.14 (6A) |
| 6 | SPI_MISO_3V | CN2.7 (DATA_OUT), IC1.4 (Y), JP1.3, SJ3.2, U$36.D12 |
| 7 | SPI_MOSI_5V | JP1.4, SJ2.2, U$36.D11, U3.11 (5A) |

## JP2 · Serial access

RXD_3V and TXD_3V reach U1.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C4.2, C5.2, C6.2, C7.2, C8.2, CN2.6 (GND), CN2.MT1 (GND), CN2.MT2 (GND), IC1.3 (GND), JP3.4, JP5.2, JP5.3 and 39 more in the pin evidence |
| 2 | RXD_3V | U1.8 (WL_RS232_RX) |
| 1 | TXD_3V | U1.6 (WL_RS232_TX) |

## JP6 · Host breakout

A0–5 reach the host. Check the shared pin labels before bus use.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | N$33 | U$36.A3 |
| 4 | N$34 | U$36.A2 |
| 5 | N$35 | U$36.A1 |
| 6 | N$36 | U$36.A0 |
| 2 | N$32 | U$36.A4 (A4/SDA) |
| 1 | N$31 | U$36.A5 (A5/SCL) |

## JP1 · SPI and control

SPI clock, MOSI, MISO and CS reach the radio branch.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C4.1, C5.1, C7.1, C8.1, CN2.4 (SD_VDD), IC1.5 (VCC), LED1.A, R3.1, U1.19 (VBAT_IN), U1.23 (VIO_HOST), U2.2 (OUT), U2.4 (OUT) and 1 more in the pin evidence |
| 8 | SD_CS_5V | JP4.4, U$36.D4, U3.5 (2A) |
| 2 | SPI_CLK_5V | JP3.5, SJ4.2, U$36.D13, U3.9 (4A) |
| 5 | SPI_CS_5V | JP3.8, R3.2, U$36.D10, U3.14 (6A) |
| 7 | SPI_IRQ_3V | JP4.5, U$36.D3, U1.14 (SPI_IRQ) |
| 3 | SPI_MISO_3V | CN2.7 (DATA_OUT), IC1.4 (Y), JP3.6, SJ3.2, U$36.D12 |
| 4 | SPI_MOSI_5V | JP3.7, SJ2.2, U$36.D11, U3.11 (5A) |
| 6 | VBAT_EN_5V | JP4.3, R2.2, U$36.D5, U3.7 (3A) |

## JP4 · Digital I/O

SD_CS, IRQ and VBAT_EN share the Arduino row.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | N$18 | U$36.D7 |
| 2 | N$19 | U$36.D6 |
| 6 | N$23 | U$36.D2 |
| 7 | N$24 | U$36.D1 |
| 8 | N$25 | U$36.D0 |
| 4 | SD_CS_5V | JP1.8, U$36.D4, U3.5 (2A) |
| 5 | SPI_IRQ_3V | JP1.7, U$36.D3, U1.14 (SPI_IRQ) |
| 3 | VBAT_EN_5V | JP1.6, R2.2, U$36.D5, U3.7 (3A) |

## JP5 · Power and control

+5V, ground and reset share the host row.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | +5V | FB1.1 (P$1), U$36.5V |
| 2 | GND | C4.2, C5.2, C6.2, C7.2, C8.2, CN2.6 (GND), CN2.MT1 (GND), CN2.MT2 (GND), IC1.3 (GND), JP2.3, JP3.4, L1.1 and 38 more in the pin evidence |
| 3 | GND | C4.2, C5.2, C6.2, C7.2, C8.2, CN2.6 (GND), CN2.MT1 (GND), CN2.MT2 (GND), IC1.3 (GND), JP2.3, JP3.4, L1.1 and 38 more in the pin evidence |
| 1 | N$26 | U$36.VIN |
| 5 | N$27 | U$36.3V |
| 7 | N$29 | U$36.IOREF |
| 6 | N$11 | SW1.B (S), SW1.B' (S1), U$36.RESET (/RESET) |
| 8 | N$30 | U$36.RESERVED |

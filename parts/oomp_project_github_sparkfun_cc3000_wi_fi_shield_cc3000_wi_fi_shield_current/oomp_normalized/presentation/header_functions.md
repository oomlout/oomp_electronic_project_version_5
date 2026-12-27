# CC3000 Wi Fi Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Serial access

GND to U2. WIFI_RX to U5. WIFI_TX to U5.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D1.C, J1.P$1 (GND), J1.P$2 (GND), JP3.7, JP4.6, JP5.3, L1.2 and 40 more in the pin evidence |
| 2 | WIFI_RX | U5.P$8 (WL_RS232_RX) |
| 1 | WIFI_TX | U5.P$6 (WL_RS232_TX) |

## JP5 · Supply rails

3.3V to U1. 5V to U1. GND to U2. VIN to U2.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C2.1, C4.1, C5.1, R1.2, R3.2, R4.2, R5.2, U1.2 (OUT), U1.4 (OUT), U3.1 (VCC), U4.4 (VCC), U5.P$19 (VBAT_IN) and 2 more in the pin evidence |
| 2 | 5V | C1.1, C3.1, JP4.2, U1.3 (IN), U2.5V |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D1.C, J1.P$1 (GND), J1.P$2 (GND), JP1.3, JP3.7, JP4.6, L1.2 and 40 more in the pin evidence |
| 4 | VIN | U2.VIN |

## JP2 · Radio control

EN_5V and INT_3.3V share the row with digital host pins.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | EN_5V | U2.D7, U3.7 (3A) |
| 3 | INT_3.3V | U2.D2, U5.P$14 (SPI_IRQ) |
| 1 | Net-(JP2-Pad1) | U2.RX |
| 2 | Net-(JP2-Pad2) | U2.TX |
| 5 | Net-(JP2-Pad5) | U2.D4 |
| 4 | Net-(U2-*D3) | U2.D3 (*D3) |
| 6 | Net-(U2-*D5) | U2.D5 (*D5) |
| 7 | Net-(U2-*D6) | U2.D6 (*D6) |

## JP3 · Shield buses

SCK, MOSI and MISO share JP4. SDA and SCL parallel U2. SD_CS and CS are separate.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | AREF | U2.AREF |
| 3 | CS_5V | U2.D10 (*D10), U3.9 (4A) |
| 7 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D1.C, J1.P$1 (GND), J1.P$2 (GND), JP1.3, JP4.6, JP5.3, L1.2 and 40 more in the pin evidence |
| 5 | MISO_3.3V | JP4.1, U2.D12, U4.7 (DO), U6.4 (Y) |
| 4 | MOSI_5V | JP4.4, U2.D11 (*D11), U3.11 (5A) |
| 2 | Net-(U2-*D9) | U2.D9 (*D9) |
| 6 | SCK_5V | JP4.3, U2.D13, U3.14 (6A) |
| 10 | SCL | U2.SCL |
| 9 | SDA | U2.SDA |
| 1 | SD_CS_5V | U2.D8, U3.5 (2A) |

## U2 · Arduino host

SDA and SCL reach JP3. MISO_3.3V, MOSI_5V and SCK_5V also reach JP4. Check enable and interrupt.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5V | 5V | C1.1, C3.1, JP4.2, JP5.2, U1.3 (IN) |
| AREF | AREF | JP3.8 |
| D10 | CS_5V | JP3.3, U3.9 (4A) |
| D7 | EN_5V | JP2.8, U3.7 (3A) |
| GND@0 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D1.C, J1.P$1 (GND), J1.P$2 (GND), JP1.3, JP3.7, JP4.6, JP5.3 and 38 more in the pin evidence |
| GND@1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D1.C, J1.P$1 (GND), J1.P$2 (GND), JP1.3, JP3.7, JP4.6, JP5.3 and 38 more in the pin evidence |
| GND@2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D1.C, J1.P$1 (GND), J1.P$2 (GND), JP1.3, JP3.7, JP4.6, JP5.3 and 38 more in the pin evidence |
| D2 | INT_3.3V | JP2.3, U5.P$14 (SPI_IRQ) |
| D12 | MISO_3.3V | JP3.5, JP4.1, U4.7 (DO), U6.4 (Y) |
| D11 | MOSI_5V | JP3.4, JP4.4, U3.11 (5A) |
| RX | Net-(JP2-Pad1) | JP2.1 |
| TX | Net-(JP2-Pad2) | JP2.2 |
| D4 | Net-(JP2-Pad5) | JP2.5 |
| D3 | Net-(U2-*D3) | JP2.4 |
| D5 | Net-(U2-*D5) | JP2.6 |
| D6 | Net-(U2-*D6) | JP2.7 |
| D9 | Net-(U2-*D9) | JP3.2 |
| RES | RESET | JP4.5, S1.3, S1.4 |
| D13 | SCK_5V | JP3.6, JP4.3, U3.14 (6A) |
| SCL | SCL | JP3.10 |
| SDA | SDA | JP3.9 |
| D8 | SD_CS_5V | JP3.1, U3.5 (2A) |
| VIN | VIN | JP5.4 |
| 3.3V | unconnected-(U2-Pad3.3V) | — |
| A0 | unconnected-(U2-PadA0) | — |
| A1 | unconnected-(U2-PadA1) | — |
| A2 | unconnected-(U2-PadA2) | — |
| A3 | unconnected-(U2-PadA3) | — |
| A4 | unconnected-(U2-PadA4) | — |
| A5 | unconnected-(U2-PadA5) | — |
| IOREF | unconnected-(U2-PadIOREF) | — |

## JP4 · AVR programming

MISO_3.3V, MOSI_5V and SCK_5V alongside RESET, 5V and GND.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header/isp`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | C1.1, C3.1, JP5.2, U1.3 (IN), U2.5V |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D1.C, J1.P$1 (GND), J1.P$2 (GND), JP1.3, JP3.7, JP5.3, L1.2 and 40 more in the pin evidence |
| 1 | MISO_3.3V | JP3.5, U2.D12, U4.7 (DO), U6.4 (Y) |
| 4 | MOSI_5V | JP3.4, U2.D11 (*D11), U3.11 (5A) |
| 5 | RESET | S1.3, S1.4, U2.RES |
| 3 | SCK_5V | JP3.6, U2.D13, U3.14 (6A) |

# Pioneer Kit Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U2 · Arduino shield

U2 connects host SPI to U1 via U3, UART to JP8 and I2C via U4 to J2. Analog, GPIO, reset and supplies reach JP4-7.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3V | C1.1, C2.1, C4.1, J2.2 (VCC), JP7.4, JP9.3, LED1.A, R2.2, R3.2, U1.4 (VCC), U3.1 (VCC), U4.1 (VREF1) |
| 5V | 5V | JP7.5, JP9.1, D1.A |
| A0 | A0 | JP6.1 |
| A1 | A1 | JP6.2 |
| A2 | A2 | JP6.3 |
| A3 | A3 | JP6.4 |
| A4 | A4 | JP6.5 |
| A5 | A5 | JP6.6 |
| AREF | AREF | JP5.8 |
| D2 | D2 | JP4.3 |
| D3 | D3 | JP4.4 |
| D4 | D4 | JP4.5 |
| D5 | D5 | JP4.6 |
| D6 | D6 | JP4.7 |
| D7 | D7 | JP4.8, S1.1 |
| D9 | D9 | JP5.2, S2.1 |
| GND@0 | GND | C1.2, C2.2, C4.2, J2.1 (GND), JP5.7, JP7.6, JP7.7, JP8.10 (GND), R1.1, R7.1, S1.3, S2.3 and 13 more in the pin evidence |
| GND@1 | GND | C1.2, C2.2, C4.2, J2.1 (GND), JP5.7, JP7.6, JP7.7, JP8.10 (GND), R1.1, R7.1, S1.3, S2.3 and 13 more in the pin evidence |
| GND@2 | GND | C1.2, C2.2, C4.2, J2.1 (GND), JP5.7, JP7.6, JP7.7, JP8.10 (GND), R1.1, R7.1, S1.3, S2.3 and 13 more in the pin evidence |
| IOREF | IOREF | JP7.2 |
| D12 | MISO | JP5.5, U1.7 (DO) |
| D11 | MOSI | JP5.4, U3.5 (2A) |
| RES | RES | JP7.3 |
| RX | RX | JP4.1, JP8.2 (DOUT) |
| D13 | SCK | JP5.6, U3.7 (3A) |
| SCL | SCL | JP5.10, R4.1, U4.6 (SCL2) |
| SDA | SDA | JP5.9, R5.1, U4.5 (SDA2) |
| TX | TX | JP4.2, U3.9 (4A) |
| VIN | VIN | JP7.8 |
| D8 | ~{CD} | JP5.1, U1.CD2 (SHIELD) |
| D10 | ~{CS} | JP5.3, U3.3 (1A) |

## JP6 · Analog row

A0 through A5 pass directly to U2.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | U2.A0 |
| 2 | A1 | U2.A1 |
| 3 | A2 | U2.A2 |
| 4 | A3 | U2.A3 |
| 5 | A4 | U2.A4 |
| 6 | A5 | U2.A5 |

## JP4 · Digital and UART

D2-7 and RX/TX meet U2. S1 grounds D7. TX reaches JP8 via U3.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | D2 | U2.D2 |
| 4 | D3 | U2.D3 (*D3) |
| 5 | D4 | U2.D4 |
| 6 | D5 | U2.D5 (*D5) |
| 7 | D6 | U2.D6 (*D6) |
| 8 | D7 | S1.1, U2.D7 |
| 1 | RX | JP8.2 (DOUT), U2.RX |
| 2 | TX | U2.TX, U3.9 (4A) |

## JP7 · Host power

U2 VIN, IOREF, 5V, 3.3V, reset and returns plus an NC label.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C1.1, C2.1, C4.1, J2.2 (VCC), JP9.3, LED1.A, R2.2, R3.2, U1.4 (VCC), U2.3.3V, U3.1 (VCC), U4.1 (VREF1) |
| 5 | 5V | JP9.1, U2.5V, D1.A |
| 6 | GND | C1.2, C2.2, C4.2, J2.1 (GND), JP5.7, JP8.10 (GND), R1.1, R7.1, S1.3, S2.3, U1.6 (GND), U1.GND1 (SHIELD) and 14 more in the pin evidence |
| 7 | GND | C1.2, C2.2, C4.2, J2.1 (GND), JP5.7, JP8.10 (GND), R1.1, R7.1, S1.3, S2.3, U1.6 (GND), U1.GND1 (SHIELD) and 14 more in the pin evidence |
| 2 | IOREF | U2.IOREF |
| 1 | NC | — |
| 3 | RES | U2.RES |
| 8 | VIN | U2.VIN |

## JP5 · SPI and I2C

U2 card lines include CS, CD, MOSI, MISO and SCK. SCL/SDA reach U4. Also exposes AREF, ground and D9 at S2.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | AREF | U2.AREF |
| 2 | D9 | S2.1, U2.D9 (*D9) |
| 7 | GND | C1.2, C2.2, C4.2, J2.1 (GND), JP7.6, JP7.7, JP8.10 (GND), R1.1, R7.1, S1.3, S2.3, U1.6 (GND) and 15 more in the pin evidence |
| 5 | MISO | U1.7 (DO), U2.D12 |
| 4 | MOSI | U2.D11 (*D11), U3.5 (2A) |
| 6 | SCK | U2.D13, U3.7 (3A) |
| 10 | SCL | R4.1, U2.SCL, U4.6 (SCL2) |
| 9 | SDA | R5.1, U2.SDA, U4.5 (SDA2) |
| 1 | ~{CD} | U1.CD2 (SHIELD), U2.D8 |
| 3 | ~{CS} | U2.D10 (*D10), U3.3 (1A) |

## JP8 · XBee socket rows

DIN takes TX_LV from U3. DOUT reaches host RX. DIO5 drives LED2 and U5 supplies VCC.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/xbee`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | GND | C1.2, C2.2, C4.2, J2.1 (GND), JP5.7, JP7.6, JP7.7, R1.1, R7.1, S1.3, S2.3, U1.6 (GND) and 15 more in the pin evidence |
| 15 | Net-(JP8-DIO5) | LED2.A |
| 2 | RX | JP4.1, U2.RX |
| 3 | TX_LV | U3.10 (4Y) |
| 1 | VCC | C6.1, C7.2, L1.P$2 (2), R9.2, TP3.P$1 (1) |
| 12 | unconnected-(JP8-CTS-Pad12) | — |
| 20 | unconnected-(JP8-DIO0-Pad20) | — |
| 19 | unconnected-(JP8-DIO1-Pad19) | — |
| 18 | unconnected-(JP8-DIO2-Pad18) | — |
| 17 | unconnected-(JP8-DIO3-Pad17) | — |
| 11 | unconnected-(JP8-DIO4-Pad11) | — |
| 13 | unconnected-(JP8-DIO9-Pad13) | — |
| 7 | unconnected-(JP8-DIO11-Pad7) | — |
| 4 | unconnected-(JP8-DIO12-Pad4) | — |
| 9 | unconnected-(JP8-DTR-Pad9) | — |
| 8 | unconnected-(JP8-RES-Pad8) | — |
| 14 | unconnected-(JP8-RES-Pad14) | — |
| 5 | unconnected-(JP8-RESET-Pad5) | — |
| 6 | unconnected-(JP8-RSSI-Pad6) | — |
| 16 | unconnected-(JP8-RTS-Pad16) | — |

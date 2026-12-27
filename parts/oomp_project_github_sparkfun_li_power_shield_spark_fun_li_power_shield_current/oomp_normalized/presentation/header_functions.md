# Spark Fun Li Power Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Battery leads

JP1 parallels the JP13 cell connector. Verify polarity.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C7.C (-), C8.1, C9.2, D1.C, JP2.4, JP2.5, JP3.2 and 24 more in the pin evidence |
| 2 | Net-(JP13-+) | JP13.2 (+), S2.2 (P) |

## JP4 · VBUS access

GND to U1. VBUS to U3.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C7.C (-), C8.1, C9.2, D1.C, JP1.1, JP2.4, JP2.5 and 24 more in the pin evidence |
| 1 | VBUS | C8.2, D2.A, JP11.VBUS, U3.4 (VIN) |

## JP2 · Host supply

3.3-ARDUINO to U4. 5V to U2. GND to U1. RST to U4. VIN to U4.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3-ARDUINO | U4.3.3V |
| 3 | 5V | C3.1, R3.1, R4.2, U2.2 (VOUT), U4.5V |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C7.C (-), C8.1, C9.2, D1.C, JP1.1, JP3.2, JP4.2 and 23 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C7.C (-), C8.1, C9.2, D1.C, JP1.1, JP3.2, JP4.2 and 23 more in the pin evidence |
| 1 | RST | U4.RES |
| 6 | VIN | U4.VIN |

## JP7 · Analog and I2C

A0 through A3 plus SDA-A4 and SCL-A5 parallel U4.

[Highlight B29](functional_blocks.html#B29) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | U4.A0 |
| 2 | A1 | U4.A1 |
| 3 | A2 | U4.A2 |
| 4 | A3 | U4.A3 |
| 6 | SCL-A5 | SJ4.3, U4.A5 |
| 5 | SDA-A4 | SJ3.3, U4.A4 |

## JP3 · Host extension

D8 through D13, AREF and GND parallel the host.

[Highlight B30](functional_blocks.html#B30) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | AREF | U4.AREF |
| 8 | D8 | U4.D8 |
| 7 | D9 | U4.D9 (*D9) |
| 6 | D10 | U4.D10 (*D10) |
| 5 | D11 | U4.D11 (*D11) |
| 4 | D12 | U4.D12 |
| 3 | D13 | U4.D13 |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C7.C (-), C8.1, C9.2, D1.C, JP1.1, JP2.4, JP2.5 and 24 more in the pin evidence |

## JP8 · Arduino serial

RX and TX share the host row with D2 to D7.

[Highlight B31](functional_blocks.html#B31) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | D2 | SJ1.2, U4.D2 |
| 5 | D3 | U4.D3 (*D3) |
| 4 | D4 | U4.D4 |
| 3 | D5 | U4.D5 (*D5) |
| 2 | D6 | U4.D6 (*D6) |
| 1 | D7 | U4.D7 |
| 8 | RX | U4.RX |
| 7 | TX | U4.TX |

## U4 · Arduino host

SDA-A4 and SCL-A5 share JP7. Check the distinct SDA-R3 and SCL-R3 nets. RX and TX parallel JP8.

[Highlight B32](functional_blocks.html#B32) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3-ARDUINO | JP2.2 |
| 5V | 5V | C3.1, JP2.3, R3.1, R4.2, U2.2 (VOUT) |
| A0 | A0 | JP7.1 |
| A1 | A1 | JP7.2 |
| A2 | A2 | JP7.3 |
| A3 | A3 | JP7.4 |
| AREF | AREF | JP3.1 |
| D2 | D2 | JP8.6, SJ1.2 |
| D3 | D3 | JP8.5 |
| D4 | D4 | JP8.4 |
| D5 | D5 | JP8.3 |
| D6 | D6 | JP8.2 |
| D7 | D7 | JP8.1 |
| D8 | D8 | JP3.8 |
| D9 | D9 | JP3.7 |
| D10 | D10 | JP3.6 |
| D11 | D11 | JP3.5 |
| D12 | D12 | JP3.4 |
| D13 | D13 | JP3.3 |
| GND@0 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C7.C (-), C8.1, C9.2, D1.C, JP1.1, JP2.4, JP2.5 and 22 more in the pin evidence |
| GND@1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C7.C (-), C8.1, C9.2, D1.C, JP1.1, JP2.4, JP2.5 and 22 more in the pin evidence |
| GND@2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C7.C (-), C8.1, C9.2, D1.C, JP1.1, JP2.4, JP2.5 and 22 more in the pin evidence |
| RES | RST | JP2.1 |
| RX | RX | JP8.8 |
| A5 | SCL-A5 | JP7.6, SJ4.3 |
| SCL | SCL-R3 | SJ4.1 |
| A4 | SDA-A4 | JP7.5, SJ3.3 |
| SDA | SDA-R3 | SJ3.1 |
| TX | TX | JP8.7 |
| VIN | VIN | JP2.6 |
| IOREF | unconnected-(U4-PadIOREF) | — |

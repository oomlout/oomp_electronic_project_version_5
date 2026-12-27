# Large Digit Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Digit signals

Pins 2 to 4 carry CLOCK, ENABLE and SER_OUT. J2 provides 12V and shares 5V and GND.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 5V | J1.5V, J2.5V, JP1.4 |
| 6 | 12V | J2.12V |
| 2 | CLOCK | J1.D5 (*D5) |
| 3 | ENABLE | J1.D6 (*D6) |
| 1 | GND | J1.GND@0 (GND), J1.GND@1 (GND), J1.GND@2 (GND), J2.GND, JP1.1 |
| 4 | SER_OUT | J1.D7 |

## J1 · Display host

D5, D6 and D7 reach JP2. SCL and SDA pass to the LIDAR socket JP1.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5V | 5V | J2.5V, JP1.4, JP2.5 |
| D5 | CLOCK | JP2.2 |
| D6 | ENABLE | JP2.3 |
| GND@0 | GND | J2.GND, JP1.1, JP2.1 |
| GND@1 | GND | J2.GND, JP1.1, JP2.1 |
| GND@2 | GND | J2.GND, JP1.1, JP2.1 |
| SCL | SCL | JP1.2 |
| SDA | SDA | JP1.3 |
| D7 | SER_OUT | JP2.4 |
| D3 | unconnected-(J1-*D3-PadD3) | — |
| D9 | unconnected-(J1-*D9-PadD9) | — |
| D10 | unconnected-(J1-*D10-PadD10) | — |
| D11 | unconnected-(J1-*D11-PadD11) | — |
| 3.3V | unconnected-(J1-Pad3.3V) | — |
| A0 | unconnected-(J1-PadA0) | — |
| A1 | unconnected-(J1-PadA1) | — |
| A2 | unconnected-(J1-PadA2) | — |
| A3 | unconnected-(J1-PadA3) | — |
| A4 | unconnected-(J1-PadA4) | — |
| A5 | unconnected-(J1-PadA5) | — |
| AREF | unconnected-(J1-PadAREF) | — |
| D2 | unconnected-(J1-PadD2) | — |
| D4 | unconnected-(J1-PadD4) | — |
| D8 | unconnected-(J1-PadD8) | — |
| D12 | unconnected-(J1-PadD12) | — |
| D13 | unconnected-(J1-PadD13) | — |
| IOREF | unconnected-(J1-PadIOREF) | — |
| RES | unconnected-(J1-PadRES) | — |
| RX | unconnected-(J1-PadRX) | — |
| TX | unconnected-(J1-PadTX) | — |
| VIN | unconnected-(J1-PadVIN) | — |

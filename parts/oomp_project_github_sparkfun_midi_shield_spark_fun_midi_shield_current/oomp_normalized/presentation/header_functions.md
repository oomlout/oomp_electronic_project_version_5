# Spark Fun MIDI Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · MIDI host

RX and TX or D8 and D9 can serve MIDI. A0/A1 take pot wipers. D2 to D4 connect buttons.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| A0 | A0 | RV2.P$2 (S) |
| A1 | A1 | RV1.P$2 (S) |
| D2 | D2 | S5.1 |
| D3 | D3 | S4.1 |
| D4 | D4 | S3.1 |
| D6 | D6 | LED2.C |
| D7 | D7 | LED1.C |
| GND@0 | GND | J2.2, RV1.P$1 (E), RV2.P$1 (E), S1.1, S3.3 (2), S4.3 (2), S5.3 (2), SJ4.1, SJ6.1, U1.5 (GND), U2.1 (/OE), U2.3 (GND) |
| GND@1 | GND | J2.2, RV1.P$1 (E), RV2.P$1 (E), S1.1, S3.3 (2), S4.3 (2), S5.3 (2), SJ4.1, SJ6.1, U1.5 (GND), U2.1 (/OE), U2.3 (GND) |
| GND@2 | GND | J2.2, RV1.P$1 (E), RV2.P$1 (E), S1.1, S3.3 (2), S4.3 (2), S5.3 (2), SJ4.1, SJ6.1, U1.5 (GND), U2.1 (/OE), U2.3 (GND) |
| TX | HARD-TX | SJ2.3 |
| RES | RESET | S1.3 (2) |
| RX | RX-I | S2.2 (P) |
| D8 | SOFT-RX | SJ1.1 |
| D9 | SOFT-TX | SJ2.1 |
| 5V | VCC | R2.2, R3.2, R5.1, R6.1, RV1.P$3 (A), RV2.P$3 (A), SJ5.1, SJ7.1, U1.8 (VCC), U2.5 (VCC) |
| D5 | unconnected-(J3-*D5-PadD5) | — |
| D10 | unconnected-(J3-*D10-PadD10) | — |
| D11 | unconnected-(J3-*D11-PadD11) | — |
| 3.3V | unconnected-(J3-Pad3.3V) | — |
| A2 | unconnected-(J3-PadA2) | — |
| A3 | unconnected-(J3-PadA3) | — |
| A4 | unconnected-(J3-PadA4) | — |
| A5 | unconnected-(J3-PadA5) | — |
| AREF | unconnected-(J3-PadAREF) | — |
| D12 | unconnected-(J3-PadD12) | — |
| D13 | unconnected-(J3-PadD13) | — |
| IOREF | unconnected-(J3-PadIOREF) | — |
| SCL | unconnected-(J3-PadSCL) | — |
| SDA | unconnected-(J3-PadSDA) | — |
| VIN | unconnected-(J3-PadVIN) | — |

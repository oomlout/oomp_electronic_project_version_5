# Spark Fun Joystick Shield Kit · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U1 · Joystick host

HORIZONTAL and VERTICAL reach U2 wipers. SEL and D3 through D6 take buttons. S6 reaches reset.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3V | — |
| 5V | 5V | U2.H1 (H+), U2.V1 (V+) |
| A2 | A2 | — |
| A3 | A3 | — |
| A4 | A4 | — |
| A5 | A5 | — |
| AREF | AREF | — |
| D3 | D3 | S1.1 |
| D4 | D4 | S2.1 |
| D5 | D5 | S3.1 |
| D6 | D6 | S4.1 |
| D7 | D7 | — |
| D8 | D8 | — |
| D9 | D9 | — |
| D10 | D10 | — |
| D11 | D11 | — |
| D12 | D12 | — |
| D13 | D13 | — |
| GND@0 | GND | S1.3 (2), S2.3 (2), S3.3 (2), S4.3 (2), S6.1, U2.B2A (SEL-), U2.H3 (H-), U2.V3 (V-) |
| GND@1 | GND | S1.3 (2), S2.3 (2), S3.3 (2), S4.3 (2), S6.1, U2.B2A (SEL-), U2.H3 (H-), U2.V3 (V-) |
| GND@2 | GND | S1.3 (2), S2.3 (2), S3.3 (2), S4.3 (2), S6.1, U2.B2A (SEL-), U2.H3 (H-), U2.V3 (V-) |
| A1 | HORIZONTAL | U2.H2 (H) |
| RES | Net-(S6-2) | S6.3 (2) |
| RX | RX | — |
| D2 | SEL | U2.B1A (SEL+) |
| TX | TX | — |
| A0 | VERTICAL | U2.V2 (V) |
| VIN | VIN | — |

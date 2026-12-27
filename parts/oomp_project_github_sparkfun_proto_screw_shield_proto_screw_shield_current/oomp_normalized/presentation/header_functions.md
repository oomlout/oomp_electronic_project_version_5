# Proto Screw Shield · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## U1 · Arduino prototyping rows

D0 to D13 and A0 to A5 accompany AREF, RST, VIN and the supply rails.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/arduino`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3.3V | 3.3V | JP2.2 |
| 5V | 5V | JP2.3, JP3.1 |
| A0 | A0 | JP1.1 |
| A1 | A1 | JP1.2 |
| A2 | A2 | JP1.3 |
| A3 | A3 | JP1.4 |
| A4 | A4 | JP1.5 |
| A5 | A5 | JP1.6, S2.3 (2) |
| AREF | AREF | JP5.8 |
| RX | D0 | JP4.1 |
| TX | D1 | JP4.2 |
| D2 | D2 | JP4.3 |
| D3 | D3 | JP4.4 |
| D4 | D4 | JP4.5 |
| D5 | D5 | JP4.6 |
| D6 | D6 | JP4.7 |
| D7 | D7 | JP4.8 |
| D8 | D8 | JP5.1 |
| D9 | D9 | JP5.2 |
| D10 | D10 | JP5.3 |
| D11 | D11 | JP5.4 |
| D12 | D12 | JP5.5 |
| D13 | D13 | JP5.6, LED1.A |
| GND@0 | GND | JP1.7, JP1.8, JP2.4, JP2.5, JP3.2, JP3.3, JP5.7, JP6.1, JP6.2, R1.P$1 (1), S1.1, S2.1 |
| GND@1 | GND | JP1.7, JP1.8, JP2.4, JP2.5, JP3.2, JP3.3, JP5.7, JP6.1, JP6.2, R1.P$1 (1), S1.1, S2.1 |
| GND@2 | GND | JP1.7, JP1.8, JP2.4, JP2.5, JP3.2, JP3.3, JP5.7, JP6.1, JP6.2, R1.P$1 (1), S1.1, S2.1 |
| RES | RST | JP2.1, S1.3 (2) |
| VIN | VIN | JP2.6, JP3.4 |

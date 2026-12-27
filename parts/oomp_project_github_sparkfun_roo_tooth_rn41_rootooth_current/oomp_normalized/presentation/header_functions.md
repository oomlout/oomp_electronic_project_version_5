# RN41 Rootooth · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Serial access

RX_5V, TX_5V and DD_5V accompany 15V and return.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 15V | C4.A (+), U1.3 (IN) |
| 5 | DD_5V | Q2.3 (D), R4.1 |
| 3 | GND | C1.2, C2.C (-), C3.C (-), C4.C (-), C5.2, R5.1, U2.1 (GND), U2.12 (GND1), U2.28 (GND2), U2.29 (GND3), U3.2 (GND) |
| 4 | RX_5V | R7.2 |
| 2 | TX_5V | Q1.3 (D), R2.1 |
| 6 | unconnected-(JP2-Pad6) | — |

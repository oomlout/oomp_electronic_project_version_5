# u-blox NEO-F10N · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · GNSS serial

RXD/TXD share J2 and the U8 bridge options JP1/4. Ground and JP8-selectable 3.3V with two open pins.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | BT1.-, C1.2, C2.2, C3.2, C8.2, C12.2, C13.2, C16.2, D1.1 (K), J1.GND, JP7.1 (A), Q1.2 (S) and 16 more in the pin evidence |
| 4 | Net-(J4-Pin_4) | JP8.1 (A) |
| 3 | RXD | JP1.2 (B), R16.2, D2.5 (K4), J2.5 (Pin_5) |
| 2 | TXD | JP4.2 (B), R15.2, D2.4 (K3), J2.6 (Pin_6) |
| 1 | unconnected-(J4-Pin_1-Pad1) | — |
| 5 | unconnected-(J4-Pin_5-Pad5) | — |

## J2 · GNSS access

Reach U3 RXD, TXD, event, PPS, reset and safe boot through series resistors. Includes 5V, 3.3V and ground.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | 3.3V | C2.1, C8.1, L2.1, U2.5 (VOUT), JP8.2 (B) |
| 7 | 5V | D8.A, JP6.1 (A) |
| 2 | EVENT | R31.2, D3.5 (K4) |
| 9 | GND | BT1.-, C1.2, C2.2, C3.2, C8.2, C12.2, C13.2, C16.2, D1.1 (K), J1.GND, JP7.1 (A), Q1.2 (S) and 16 more in the pin evidence |
| 3 | PPS | Q1.1 (G), R30.2, D3.4 (K3) |
| 5 | RXD | JP1.2 (B), R16.2, D2.5 (K4), J4.3 (Pin_3) |
| 6 | TXD | JP4.2 (B), R15.2, D2.4 (K3), J4.2 (Pin_2) |
| 1 | ~{RESET} | R12.2, R34.1, D3.1 (K1) |
| 4 | ~{SAFEBOOT} | R29.2, D3.3 (K2) |

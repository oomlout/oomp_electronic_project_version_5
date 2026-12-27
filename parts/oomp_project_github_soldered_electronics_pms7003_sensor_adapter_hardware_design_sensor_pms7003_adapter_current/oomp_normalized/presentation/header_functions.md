# PMS7003 Adapter · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K2 · PMS7003 sensor interface

SET, RESET, TX and RX share K1 nets. Pins 1 and 10 receive the 5V boost rail, 2 and 9 return to GND and 3 and 4 are unassigned.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | C1.2, C2.2, U1.4 (VOUT) |
| 10 | 5V | C1.2, C2.2, U1.4 (VOUT) |
| 2 | GND | C1.1, C2.1, C3.1, K1.5, U1.2 (GND) |
| 9 | GND | C1.1, C2.1, C3.1, K1.5, U1.2 (GND) |
| 8 | RESET | K1.2 |
| 7 | RX | K1.4 |
| 5 | SET | K1.1 |
| 6 | TX | K1.3 |
| 3 | unconnected-(K2-Pad3) | — |
| 4 | unconnected-(K2-Pad4) | — |

## K1 · PMS7003 host interface

SET, RESET, TX and RX connect directly to K2. VCC feeds L1 and the boost circuit. GND is shared.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GND | C1.1, C2.1, C3.1, K2.2, K2.9, U1.2 (GND) |
| 2 | RESET | K2.8 |
| 4 | RX | K2.7 |
| 1 | SET | K2.5 |
| 3 | TX | K2.6 |
| 6 | VCC | C3.2, L1.2 |

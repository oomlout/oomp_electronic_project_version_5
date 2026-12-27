# Blue SMi RF Chip Ant · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Digital I/O

PIO4 reaches U1 and R9.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | PIO4 | R9.2, U1.22 (PIO4) |

## JP1 · Serial access

RX_5V and CTS_5V use R5 and R2. TX_5V and RTS_5V cross Q1 and Q2.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | CTS_5V | R2.2 |
| 3 | GND | C1.C (-), C3.C (-), C4.2, R1.2, R6.2, R9.1, U1.1 (GND), U1.12 (GND1), U1.28 (GND2), U1.29 (GND3), U3.2 (GND) |
| 6 | RTS_5V | Q2.3 (D), R8.2 |
| 5 | RX_5V | R5.2 |
| 4 | TX_5V | Q1.3 (D), R4.2 |
| 2 | VCC | C1.A (+), R4.1, R8.1, U3.1 (IN), U3.3 (EN) |

# Logic Level Bidirectional · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Low-side logic channels

LV1 through LV4 expose the low side of the four-channel translator alongside LV and GND.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | JP2.4 |
| 4 | LV | Q1.1 (G), Q2.1 (G), Q3.1 (G), Q4.1 (G), R1.1, R2.1, R3.1, R6.1 |
| 6 | LV1 | Q1.2 (S), R3.2 |
| 5 | LV2 | Q3.2 (S), R2.2 |
| 2 | LV3 | Q4.2 (S), R1.2 |
| 1 | LV4 | Q2.2 (S), R6.2 |

## JP2 · High-side logic channels

HV1 through HV4 expose the high side of the four-channel translator alongside HV and GND.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | JP1.3 |
| 3 | HV | R4.1, R5.1, R7.1, R10.1 |
| 1 | HV1 | Q1.3 (D), R4.2 |
| 2 | HV2 | Q3.3 (D), R10.2 |
| 5 | HV3 | Q4.3 (D), R5.2 |
| 6 | HV4 | Q2.3 (D), R7.2 |

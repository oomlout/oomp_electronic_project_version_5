# Logic Level Converter · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Low-side RX and TX

RX_LV, RX2_LV, TX_LV and TX2_LV expose the low side of the converter beside LV and GND.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | JP2.4, R5.1, R9.1 |
| 4 | LV | Q1.1 (G), Q2.1 (G), R3.1, R6.1 |
| 2 | RX2_LV | R8.1, R9.2 |
| 5 | RX_LV | R1.1, R5.2 |
| 1 | TX2_LV | Q2.2 (S), R6.2 |
| 6 | TX_LV | Q1.2 (S), R3.2 |

## JP2 · High-side RX and TX

RX_HV, RX2_HV, TX_HV and TX2_HV expose the high side of the converter beside HV and GND.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | JP1.3, R5.1, R9.1 |
| 3 | HV | R4.1, R7.1 |
| 5 | RX2_HV | R8.2 |
| 2 | RX_HV | R1.2 |
| 6 | TX2_HV | Q2.3 (D), R7.2 |
| 1 | TX_HV | Q1.3 (D), R4.2 |

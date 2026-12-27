# Adafruit FET 4 Channel Shifter · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Translator source side

Q1 through Q4 source contacts share this row with +3V3 and GND.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | +3V3 | Q1.1 (G), Q2.1 (G), Q3.1 (G), Q4.1 (G), R1.2, R4.1, R5.1, R8.1 |
| 1 | GND | JP4.1 |
| 5 | Net-(Q1-S) | Q1.2 (S), R1.1 |
| 4 | Net-(Q2-S) | Q2.2 (S), R4.2 |
| 3 | Net-(Q3-S) | Q3.2 (S), R5.2 |
| 2 | Net-(Q4-S) | Q4.2 (S), R8.2 |

## JP4 · Translator drain side

Q1 through Q4 drain contacts share this row with +5V and GND.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | +5V | R2.2, R3.1, R6.1, R7.1 |
| 1 | GND | JP3.1 |
| 5 | Net-(Q1-D) | Q1.3 (D), R2.1 |
| 4 | Net-(Q2-D) | Q2.3 (D), R3.2 |
| 3 | Net-(Q3-D) | Q3.3 (D), R6.2 |
| 2 | Net-(Q4-D) | Q4.3 (D), R7.2 |

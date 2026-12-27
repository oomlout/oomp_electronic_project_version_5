# SN74 HC165 Shift In Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Shift register input

SERIAL_IN accompanies CLK, SHIFT/LOAD and CLK_ENABLE for shifting in another register.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | CLK | JP3.4, U1.2 (CLK) |
| 2 | GND | C1.2, JP3.2, R1.1, U1.8 (GND) |
| 6 | SERIAL_IN | U1.10 (SER) |
| 5 | SHIFT/~{LOAD} | JP3.5, U1.1 (SH/~{LD}) |
| 1 | VCC | C1.1, JP3.1, U1.16 (VCC) |
| 3 | ~{CLK_ENABLE} | JP3.3, R1.2, U1.15 (CLK_INH) |

## JP3 · Shift register output

SERIAL_OUT provides serial readout alongside CLK, SHIFT/LOAD and CLK_ENABLE.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | CLK | JP2.4, U1.2 (CLK) |
| 2 | GND | C1.2, JP2.2, R1.1, U1.8 (GND) |
| 6 | SERIAL_OUT | U1.9 (QH) |
| 5 | SHIFT/~{LOAD} | JP2.5, U1.1 (SH/~{LD}) |
| 1 | VCC | C1.1, JP2.1, U1.16 (VCC) |
| 3 | ~{CLK_ENABLE} | JP2.3, R1.2, U1.15 (CLK_INH) |

## JP1 · Shift register inputs

A through H carry the eight parallel inputs for serial readout.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A | U1.11 (A) |
| 2 | B | U1.12 (B) |
| 3 | C | U1.13 (C) |
| 4 | D | U1.14 (D) |
| 5 | E | U1.3 (E) |
| 6 | F | U1.4 (F) |
| 7 | G | U1.5 (G) |
| 8 | H | U1.6 (H) |

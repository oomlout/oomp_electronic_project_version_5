# Spark Fun Shift Register Breakout 74 HC595 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** U1 74HC595 title versus 74LS595D

## JP2 · Shift register input

SERIAL_IN reaches U1 SER alongside CLOCK, LATCH_CLOCK, RESET and OUTPUT_ENABLE.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | /OUTPUT_ENABLE | JP3.4, U1.13 (G) |
| 3 | /RESET | JP3.3, U1.10 (SCL) |
| 5 | CLOCK | JP3.5, U1.11 (SCK) |
| 2 | GND | JP3.2, U1.8 (GND) |
| 6 | LATCH_CLOCK | JP3.6, U1.12 (RCK) |
| 7 | SERIAL_IN | U1.14 (SER) |
| 1 | VCC | JP3.1, U1.16 (VCC) |

## JP3 · Shift register cascade

SERIAL_OUT reaches U1 QH* to feed the next stage alongside shared clock and control signals.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | /OUTPUT_ENABLE | JP2.4, U1.13 (G) |
| 3 | /RESET | JP2.3, U1.10 (SCL) |
| 5 | CLOCK | JP2.5, U1.11 (SCK) |
| 2 | GND | JP2.2, U1.8 (GND) |
| 6 | LATCH_CLOCK | JP2.6, U1.12 (RCK) |
| 7 | SERIAL_OUT | U1.9 (QH*) |
| 1 | VCC | JP2.1, U1.16 (VCC) |

## JP1 · Shift register outputs

The eight contacts reach U1 QA through QH to expose the parallel outputs.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(U1-QA) | U1.15 (QA) |
| 2 | Net-(U1-QB) | U1.1 (QB) |
| 3 | Net-(U1-QC) | U1.2 (QC) |
| 4 | Net-(U1-QD) | U1.3 (QD) |
| 5 | Net-(U1-QE) | U1.4 (QE) |
| 6 | Net-(U1-QF) | U1.5 (QF) |
| 7 | Net-(U1-QG) | U1.6 (QG) |
| 8 | Net-(U1-QH) | U1.7 (QH) |

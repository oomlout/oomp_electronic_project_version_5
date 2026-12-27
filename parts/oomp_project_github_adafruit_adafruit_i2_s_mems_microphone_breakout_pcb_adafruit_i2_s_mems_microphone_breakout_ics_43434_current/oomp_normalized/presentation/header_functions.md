# Adafruit I2 S MEMS Microphone Breakout ICS 43434 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²S microphone

BCLK and WS reach IC1 directly, DATA via R1. SELECT has a pull-down. Pins 1 and 2 supply VDD and GND.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | BCLK | IC1.4 (BCLK) |
| 4 | DATA | R1.2 |
| 2 | GND | C2.2, C4.2, IC1.3 (GND), R2.1, R3.1 |
| 6 | SELECT | IC1.2 (SELECT), R2.2 |
| 1 | VDD | C2.1, C4.1, IC1.5 (VDD) |
| 5 | WS | IC1.1 (WS) |

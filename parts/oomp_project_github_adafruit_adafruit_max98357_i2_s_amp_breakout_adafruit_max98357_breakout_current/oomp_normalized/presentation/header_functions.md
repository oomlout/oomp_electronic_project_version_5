# Adafruit MAX98357 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²S speaker driver

BCLK, LRCLK and DIN reach U1. SD_MODE has a 1M pull to VDD. GAIN reaches U1 directly.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | BCLK | U1.16 (BCLK) |
| 5 | DIN | U1.1 (DIN) |
| 4 | GAIN | U1.2 (GAIN) |
| 2 | GND | C1.2, C2.2, C4.2, C5.2, U1.11 (GND), U1.15 (GND), U1.3 (GND), U1.THERMAL (GND) |
| 7 | LRCLK | U1.14 (LRCLK) |
| 3 | SD_MODE | R1.1, U1.4 (~{SD_MODE}) |
| 1 | VDD | C1.1, C2.1, R1.2, U1.7 (VDD), U1.8 (VDD) |

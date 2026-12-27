# Spark Fun I2 S Audio Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · I²S speaker driver

LRCLK, BCLK and DIN feed IC1. GAIN and SD set controls. SD also reaches JP1 and JP2.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | BCLK | IC1.P$16 (BCLK) |
| 3 | DIN | IC1.P$1 (DIN) |
| 4 | GAIN | IC1.P$2 (GAIN) |
| 6 | GND | C1.2, C2.2, IC1.P$11 (GND), IC1.P$15 (GND), IC1.P$3 (GND), IC1.P$EP (GND) |
| 1 | LRCLK | IC1.P$14 (LRCLK) |
| 7 | VDD | C1.1, C2.1, IC1.P$7 (VDD), IC1.P$8 (VDD), JP1.1, R1.2, R2.2 |
| 5 | ~{SD} | IC1.P$4 (~{SD_MODE}), JP1.2, JP2.1 |

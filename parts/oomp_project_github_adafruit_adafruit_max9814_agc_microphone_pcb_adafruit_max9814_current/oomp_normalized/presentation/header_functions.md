# Adafruit MAX9814 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Mic output and gain

Pins 1 and 2 reach GND and VDD via FB2 and FB1. Pins 3–5 carry GAIN, OUTPUT from MICOUT and A/R.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | A/R | U$1.P$9 (A/R) |
| 3 | GAIN | U$1.P$10 (GAIN) |
| 2 | N$2 | FB1.1 (P$1) |
| 1 | N$3 | FB2.1 (P$1) |
| 4 | OUTPUT | U$1.P$6 (MICOUT) |

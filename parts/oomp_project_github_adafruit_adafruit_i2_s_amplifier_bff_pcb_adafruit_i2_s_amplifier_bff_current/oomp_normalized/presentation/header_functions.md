# Adafruit I2 S Amplifier BFF · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²S DIN

DIN reaches U1 directly and has a link via SJ3 to A0. Cut state unknown.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DIN | SJ3.2, U1.1 (DIN) |

## JP4 · I²S LRCLK

LRCLK reaches U1 directly and has a link via SJ2 to A1. Cut state unknown.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | LRCLK | SJ2.2, U1.14 (LRCLK) |

## JP5 · I²S BCLK

BCLK reaches U1 directly and has a link via SJ1 to A2. Cut state unknown.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | BCLK | SJ1.2, U1.16 (BCLK) |

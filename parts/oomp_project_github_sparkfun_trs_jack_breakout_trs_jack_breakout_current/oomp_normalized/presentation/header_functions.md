# TRS Jack Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Pin adapter

Adapt between contact patterns · Exposes GND

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GND | JP1.SLEEVE (EARTH), JP2.1 |
| 6 | Net-(JP1-EARTH-NORM) | JP1.SLEEVE-NORM (EARTH-NORM) |
| 3 | Net-(JP1-PadRING) | JP1.RING |
| 4 | Net-(JP1-PadRING-NORM) | JP1.RING-NORM |
| 1 | Net-(JP1-PadTIP) | JP1.TIP |
| 2 | Net-(JP1-PadTIP-NORM) | JP1.TIP-NORM |

## JP2 · Ground access

Connect the common return · Exposes GND

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | JP1.SLEEVE (EARTH), JP3.5 |

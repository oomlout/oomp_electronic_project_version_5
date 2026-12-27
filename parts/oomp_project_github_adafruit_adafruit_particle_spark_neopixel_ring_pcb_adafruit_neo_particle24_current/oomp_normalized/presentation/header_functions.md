# Adafruit Neo Particle24 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Pixel data input

DIN enters IC1 and R1 before LED1. Check SJ2 for D6.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DIN | IC1.2 (I), SJ2.1 |

## JP2 · Pixel data output

LED24 DO reaches this contact for cascading.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(LED24-DO) | LED24.2-DOUT (DO) |

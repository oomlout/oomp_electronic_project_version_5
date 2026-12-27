# Adafruit Neo Pixel Driver BFF · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Pixel buffer input

NEOPIXEL reaches IC2 input and all six jumper options. NEO0 carries the buffered output via R1.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | NEOPIXEL | IC2.2 (I), SJ1.2, SJ2.2, SJ3.1, SJ4.2, SJ5.2, SJ6.1 |

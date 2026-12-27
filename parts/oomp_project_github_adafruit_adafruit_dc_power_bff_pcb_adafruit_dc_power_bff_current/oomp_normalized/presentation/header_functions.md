# Adafruit DC Power BFF · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · Module enable

EN reaches IC1 and R1 to the post-diode rail.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | EN | IC1.17 (EN), R1.2 |

## JP5 · Return

GND connects to the input jacks and the module returns.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.C, IC1.12 (PGND), IC1.13 (PGND), IC1.14 (PGND), IC1.3 (AGND), J1.1, JP3.6 and 3 more in the pin evidence |

## JP1 · Host row

A0 to A3, SCL, SDA and TX have no second terminal on this board.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | — |
| 2 | A1 | — |
| 3 | A2 | — |
| 4 | A3 | — |
| 6 | SCL | — |
| 5 | SDA | — |
| 7 | TX | — |

## JP3 · Host supply

Pin 7 takes +5V from IC1. Pin 6 is GND. RX, SCK, MOSI, MISO and 3.3V have no peer.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | +5V | C3.1, C4.1, C5.1, IC1.7 (OUT), IC1.8 (OUT), IC1.9 (OUT), R2.1, R4.1 |
| 5 | 3.3V | — |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, D2.C, IC1.12 (PGND), IC1.13 (PGND), IC1.14 (PGND), IC1.3 (AGND), J1.1, JP5.1 and 3 more in the pin evidence |
| 3 | MISO | — |
| 4 | MOSI | — |
| 1 | RX | — |
| 2 | SCK | — |

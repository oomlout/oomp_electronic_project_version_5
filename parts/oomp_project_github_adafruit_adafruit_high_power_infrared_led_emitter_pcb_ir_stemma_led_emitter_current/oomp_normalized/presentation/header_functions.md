# IR STEMMA LED Emitter · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Emitter control

Pin 1 drives Q1 and the optional red indicator via SJ2. Pins 2 and 3 supply VIN and ground.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, D1.C, D2.C, JP2.3, Q1.2 (S), R2.1, X4.1 |
| 1 | SIGNAL | JP2.1, Q1.1 (G), R2.2, SJ2.2, X4.3 |
| 2 | VIN | C1.1, JP2.2, R4.2, R5.2, R6.2, SJ1.2, X4.2 |

## JP2 · Emitter control

Pin 1 drives Q1 and the optional red indicator via SJ2. Pins 2 and 3 supply VIN and ground.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, D1.C, D2.C, JP1.3, Q1.2 (S), R2.1, X4.1 |
| 1 | SIGNAL | JP1.1, Q1.1 (G), R2.2, SJ2.2, X4.3 |
| 2 | VIN | C1.1, JP1.2, R4.2, R5.2, R6.2, SJ1.2, X4.2 |

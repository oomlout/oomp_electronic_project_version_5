# Spark Funws2812b Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · LED data

Connect the LED data path · Exposes DI, GND, VCC

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | DI | U1.4 (DIN) |
| 1 | GND | C1.1, JP2.1, U1.3 (VSS) |
| 3 | VCC | C1.2, JP2.3, U1.1 (VDD) |

## JP2 · LED data

Connect the LED data path · Exposes DO, GND, VCC

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | DO | U1.2 (DOUT) |
| 1 | GND | C1.1, JP1.1, U1.3 (VSS) |
| 3 | VCC | C1.2, JP1.3, U1.1 (VDD) |

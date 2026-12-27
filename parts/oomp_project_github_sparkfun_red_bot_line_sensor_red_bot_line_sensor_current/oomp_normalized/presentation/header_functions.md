# Red Bot Line Sensor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Line sensor output

Pins 1 and 2 are GND and 5V. Pin 3 reaches U1 collector and R2 without a comparator.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | R1.2, R2.2 |
| 1 | GND | U1.2 (K), U1.4 (E) |
| 3 | Net-(U1-C) | R2.1, U1.3 (C) |

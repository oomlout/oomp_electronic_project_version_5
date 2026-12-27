# Pi GRRL Zero buttonpad · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## HEADER0 · Gamepad buttons

Four lines reach B1 through B4 alongside their ground return.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | GND | B1.3 (P), B1.4 (P1), B2.3 (P), B2.4 (P1), B3.3 (P), B3.4 (P1), B4.3 (P), B4.4 (P1) |
| 6 | GND | B1.3 (P), B1.4 (P1), B2.3 (P), B2.4 (P1), B3.3 (P), B3.4 (P1), B4.3 (P), B4.4 (P1) |
| 1 | Net-(B1-S) | B1.1 (S), B1.2 (S1) |
| 2 | Net-(B2-S) | B2.1 (S), B2.2 (S1) |
| 4 | Net-(B3-S) | B3.1 (S), B3.2 (S1) |
| 3 | Net-(B4-S) | B4.1 (S), B4.2 (S1) |

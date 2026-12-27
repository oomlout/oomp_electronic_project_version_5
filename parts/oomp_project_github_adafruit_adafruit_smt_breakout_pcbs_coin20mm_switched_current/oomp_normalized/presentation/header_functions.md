# coin20mm switched · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## CN1 · Switched coin cell contacts

The 3V net reaches B1 positive and the switch common. SW1 S is available separately.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3V | B1.+$1 (+), B1.+$2 (+), SW1.P1 (P), SW1.P2 (P) |
| 1 | GND | B1.- |
| 2 | GND | B1.- |
| 4 | Net-(SW1A-S) | SW1.S1 (S), SW1.S2 (S) |

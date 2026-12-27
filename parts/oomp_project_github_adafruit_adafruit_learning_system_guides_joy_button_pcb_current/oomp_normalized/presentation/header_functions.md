# joy button pcb · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## HEADER0 · Gamepad buttons

A, B, X and Y carry individual button signals alongside GND.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A | S1.1 (P), S1.2 (P1) |
| 2 | B | S2.1 (P), S2.2 (P1) |
| 5 | GND | S1.3 (S), S1.4 (S1), S2.3 (S), S2.4 (S1), S3.3 (S), S3.4 (S1), S4.3 (S), S4.4 (S1) |
| 6 | GND | S1.3 (S), S1.4 (S1), S2.3 (S), S2.4 (S1), S3.3 (S), S3.4 (S1), S4.3 (S), S4.4 (S1) |
| 3 | X | S3.1 (P), S3.2 (P1) |
| 4 | Y | S4.1 (P), S4.2 (P1) |

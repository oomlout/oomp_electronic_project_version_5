# Spark Fun 5 Way Tactile Switch Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Five-way navigation switch

UP, DOWN, LEFT, RIGHT and CENTER expose the five switch positions.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | CENTER | R2.1, S1.CTR (CENT) |
| 5 | DOWN | R4.1, S1.D (DOWN) |
| 7 | GND | S1.GND |
| 4 | LEFT | R3.1, S1.C (LEFT) |
| 6 | RIGHT | R5.1, S1.B (RIGHT) |
| 2 | UP | R1.1, S1.A (UP) |
| 1 | VCC | R1.2, R2.2, R3.2, R4.2, R5.2 |

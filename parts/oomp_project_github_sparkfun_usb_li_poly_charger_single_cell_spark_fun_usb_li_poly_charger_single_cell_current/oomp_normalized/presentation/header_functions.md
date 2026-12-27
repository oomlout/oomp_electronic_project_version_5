# Spark Fun USB Li Poly Charger Single Cell · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Battery connector access

The positive contact shares U1 VBAT and the positive pins of J2 and J3 alongside GND.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.1, C2.2, J1.GND (GNDBREAK), J1.P$4 (GND), J2.1 (-), J3.1 (-), JP2.1, PROG0.P$1 (1), R-PROG1.1, R-PROG2.1, U1.2 (VSS), X1.GND |
| 2 | Net-(J2-+) | C2.1, J2.2 (+), J3.2 (+), JP2.2, U1.3 (VBAT) |

## JP2 · Battery connector access

The positive contact shares U1 VBAT and the positive pins of J2 and J3 alongside GND.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.1, C2.2, J1.GND (GNDBREAK), J1.P$4 (GND), J2.1 (-), J3.1 (-), JP1.1, PROG0.P$1 (1), R-PROG1.1, R-PROG2.1, U1.2 (VSS), X1.GND |
| 2 | Net-(J2-+) | C2.1, J2.2 (+), J3.2 (+), JP1.2, U1.3 (VBAT) |

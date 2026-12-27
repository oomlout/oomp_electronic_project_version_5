# Spark Fun Buck Regulator AP63357 DV 7 Baby Buck5 V · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Power and control

Connect supply rails and control signals · Exposes 5V, EN, GND, VIN · connects to U1 AP63357

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5V | C1.1, C3.1, C4.1, L1.P$2 (2), R1.2 |
| 1 | EN | R3.1, R4.2, U1.P$2 (EN) |
| 3 | GND | C3.2, C4.2, C5.2, C6.2, R2.1, R4.1, U1.P$4 (COMP), U1.P$8 (GND) |
| 2 | VIN | C5.1, C6.1, R3.2, U1.P$1 (VIN) |

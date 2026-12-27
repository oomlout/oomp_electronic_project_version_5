# Spark Fun Baby Buck Regulator AP63203 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Power and control

Connect supply rails and control signals · Exposes 3.3V, EN, GND, VIN · connects to R1 100k / R2 100k

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3.1, C4.1, L1.P$2 (2), U1.1 (FB) |
| 4 | EN | R1.1, R2.2, U1.2 (EN) |
| 2 | GND | C1.2, C3.2, C4.2, R2.1, U1.4 (GND) |
| 3 | VIN | C1.1, R1.2, U1.3 (VIN) |

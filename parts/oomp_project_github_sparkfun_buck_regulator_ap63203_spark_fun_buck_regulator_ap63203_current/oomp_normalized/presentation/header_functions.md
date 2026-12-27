# Spark Fun Buck Regulator AP63203 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Power and control

Connect supply rails and control signals · Exposes 3.3V, EN, GND, VIN · connects to R1 100k / R2 100k

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C3.1, C4.1, J1.4, L1.P$2 (2), PWR0.2, U1.1 (FB) |
| 1 | EN | R1.1, R2.2, U1.2 (EN) |
| 3 | GND | C1.2, C3.2, C4.2, D1.C, J1.2, J1.3, J3.GND, R2.1, U1.4 (GND) |
| 4 | GND | C1.2, C3.2, C4.2, D1.C, J1.2, J1.3, J3.GND, R2.1, U1.4 (GND) |
| 2 | VIN | C1.1, J1.1, J3.PWR, R1.2, U1.3 (VIN) |

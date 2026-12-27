# Buck Regulator AP3429 A 1 V8 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · Power and control

Connect supply rails and control signals · Exposes EN, GND, VIN, VOUT · connects to R4 100k / U1 AP3429/A

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | EN | R4.1, U1.1 (EN) |
| 3 | GND | C1.2, C3.2, C4.2, C5.2, C6.2, D1.C, J1.2, J1.3, J2.GND, R2.1, U1.2 (GND) |
| 4 | GND | C1.2, C3.2, C4.2, C5.2, C6.2, D1.C, J1.2, J1.3, J2.GND, R2.1, U1.2 (GND) |
| 2 | VIN | C1.1, J1.1, J2.PWR, R4.2, U1.4 (VIN) |
| 5 | VOUT | C2.1, C3.1, C4.1, C5.1, C6.1, J1.4, L1.P$2 (2), PWR0.2, R1.2 |

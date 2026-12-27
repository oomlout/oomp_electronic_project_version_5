# Spark Fun Buck Boost · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · Power and control

Connect supply rails and control signals · Exposes GND, PG, PS, VIN, VOUT, ~{EN} · connects to U1 TPS63070 / R7 10k

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, D1.C, J1.1, J4.2 and 5 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, D1.C, J1.1, J4.2 and 5 more in the pin evidence |
| 2 | PG | U1.P$2 (PG) |
| 4 | PS | R7.1, U1.P$1 (PS/SYNC) |
| 7 | VIN | C1.1, C2.1, C3.1, C9.1, J4.1, R1.2, R7.2, U1.P$12/13 (VIN) |
| 1 | VOUT | C5.1, C6.1, C7.1, C8.1, J1.2, JP1.2, S1.3, U1.P$7/8 (VOUT) |
| 6 | ~{EN} | R1.1, U1.P$14 (~{EN}) |

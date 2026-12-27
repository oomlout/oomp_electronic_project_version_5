# Adafruit LM73100 Ideal Diode Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Power and control

Connect supply rails and control signals · Exposes DVDT, EN, GND, IMON, OVLO, PGOOD, PGTH and more · connects to U1 LM73100RPWR / R2 580K

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | DVDT | C3.2, U1.7 (DVDT) |
| 7 | EN | R1.1, R2.2, U1.1 (EN/UVLO) |
| 8 | GND | C1.1, C2.1, R3.2, R4.2, R7.1, R8.1, U1.8 (GND), X1.1, X2.2 |
| 2 | IMON | R8.2, U1.9 (IMON) |
| 6 | OVLO | R2.1, R3.1, U1.2 (OVLO) |
| 5 | PGOOD | U1.3 (PG) |
| 4 | PGTH | U1.4 (PGTH) |
| 9 | VIN | C1.2, R1.2, U1.5 (IN), X1.2 |
| 1 | VOUT | C2.2, SJ1.1, U1.6 (OUT), X2.1 |

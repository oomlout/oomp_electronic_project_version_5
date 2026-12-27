# Adafruit Verter TPS63060 2 A Boost Buck · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Verify L1 marked NRS5030T1R0NMGJ against TDK_VLC5045 before reuse.

## JP1 · Power and control

Connect supply rails and control signals · Exposes 5.0V, ENABLE, GND, PG, PS, VIN · connects to U1 TPS63060 / R5 105K

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | 5.0V | C5.1, C6.1, C7.1, C8.1, CN1.VBUS, D1.A, R1.2, R3.2, R9.2, R11.2, U1.9 (VOUT), X2.2 |
| 2 | ENABLE | R5.2, U1.3 (EN) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, CN1.GND, Q1.2 (S), R2.1, R6.2 and 16 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, CN1.GND, Q1.2 (S), R2.1, R6.2 and 16 more in the pin evidence |
| 5 | PG | Q1.1 (G), R3.1, U1.5 (PG) |
| 4 | PS | R6.1, U1.4 (PSYNC) |
| 1 | VIN | C1.1, C2.1, R5.1, U1.2 (VIN), X1.2 |

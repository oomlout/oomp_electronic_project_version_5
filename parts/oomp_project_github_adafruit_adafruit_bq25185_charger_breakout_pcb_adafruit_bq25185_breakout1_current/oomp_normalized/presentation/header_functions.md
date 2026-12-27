# Adafruit bq25185 Breakout1 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP7 · Charging settings and status

CE, ISET, VSET and THERM expose charger controls. STAT1 and STAT2 report status.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | /CE | IC1.4 (/CE), R6.2 |
| 3 | ISET | IC1.8 (ISET), R10.1, R11.1, SJ3.1 |
| 4 | STAT1 | IC1.9 (STAT1), R2.1 |
| 5 | STAT2 | IC1.3 (STAT2), R1.1 |
| 1 | THERM | IC1.6 (TS/MR), SJ1.2 |
| 2 | VSET | IC1.7 (VSET), R12.1, SJ2.2 |

## JP1 · Battery and system rails

VBAT reaches IC1 VBAT. The 5.0V net reaches IC1 VSYS. N$11 reaches D1 anode. Verify actual rail voltages.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5.0V | C3.1, CHG0.A, FAULT0.A, IC1.1 (VSYS), VSYS0.2, VSYSOK0.A |
| 1 | GND | C2.2, C3.2, C4.2, IC1.5 (GND), IC1.PAD (GND), R3.2, R4.1, R5.1, R6.1, R7.1, R8.2, R9.2 and 11 more in the pin evidence |
| 3 | GND | C2.2, C3.2, C4.2, IC1.5 (GND), IC1.PAD (GND), R3.2, R4.1, R5.1, R6.1, R7.1, R8.2, R9.2 and 11 more in the pin evidence |
| 5 | GND | C2.2, C3.2, C4.2, IC1.5 (GND), IC1.PAD (GND), R3.2, R4.1, R5.1, R6.1, R7.1, R8.2, R9.2 and 11 more in the pin evidence |
| 2 | N$11 | D1.A |
| 6 | VBAT | C4.1, IC1.2 (VBAT), VBAT0.2 |

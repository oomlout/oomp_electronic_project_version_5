# CCS811 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA, VIN, ~{INT}, ~{RESET} and more · connects to Q3 2N7002D / U3 CCS811

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, Q3.2 (G), Q3.5 (G), R1.3 (1), R1.4 (1), R2.6 (2), R2.7 (2), R2.8 (2), U2.5 (OUT), U3.6 (VDD) |
| 3 | GND | C1.2, C2.2, C3.2, R2.5 (2), U2.2 (GND), U3.THERMAL (GND) |
| 5 | SCL | Q3.6 (D), R1.8 (2) |
| 4 | SDA | Q3.3 (D), R1.7 (2) |
| 1 | VIN | C2.1, R1.1, R1.2 (1), U2.1 (IN), U2.3 (EN) |
| 8 | ~{INT} | U3.3 (~{INT}) |
| 7 | ~{RESET} | D1.C |
| 6 | ~{WAKE} | D2.C |

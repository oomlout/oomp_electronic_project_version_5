# Adafruit STSPIN220 Stepper Motor Driver · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Stepper control

STEP, DIR, MS1 and MS2 reach X1. RESET shares STBY and ENABLE shares FAULT. VDD feeds R1 bias.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | DIR | D1.A, D3.C, R1.2 (1), X1.1 (DIR/MS4) |
| 7 | ENABLE | CEN0.1, R3.1, X1.13 (EN/FAULT) |
| 2 | GND | C2.1, C3.1, C4.-, C5.2, C8.2, CEN0.2, COFF0.2, CSTBY0.2, JP1.5, R11.1, R12.1, ROFF0.1 and 5 more in the pin evidence |
| 5 | MS1 | R1.3 (1), X1.16 (MS1) |
| 6 | MS2 | R1.4 (1), X1.15 (MS2) |
| 8 | RESET | CSTBY0.1, R2.1, X1.14 (STBY/RESET) |
| 4 | STEP | D2.A, R1.1, X1.2 (STEP/MS3) |
| 1 | VDD | C2.2, C3.2, R1.5 (2), R1.6 (2), R1.7 (2), R1.8 (2), R2.2, R3.2, R4.2, R5.2 |

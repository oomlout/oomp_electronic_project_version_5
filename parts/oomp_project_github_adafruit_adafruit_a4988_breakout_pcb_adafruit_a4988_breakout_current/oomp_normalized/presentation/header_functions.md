# Adafruit A4988 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · Stepper controls

DIR, STEP, MS1–3, RESET, SLEEP and ENABLE reach U1 with VDD and GND. VMOTOR is separate on JP1.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | DIR | D1.A, D3.C, R6.1, U1.19 (DIR) |
| 10 | ENABLE | R3.2, U1.2 (ENABLE) |
| 2 | GND | C2.1, C3.1, C4.-, C5.2, C7.2, JP1.5, R1.1, R2.1, R3.1, R5.3 (1), R5.6 (2), R5.7 (2) and 6 more in the pin evidence |
| 5 | MS1 | R8.1, U1.9 (MS1) |
| 6 | MS2 | R10.1, U1.10 (MS2) |
| 7 | MS3 | R9.4 (1), U1.11 (MS3) |
| 8 | RESET | R9.3 (1), U1.12 (RESET) |
| 9 | SLEEP | R9.1, U1.14 (SLEEP) |
| 4 | STEP | D2.A, R7.1, U1.16 (STEP) |
| 1 | VDD | C2.2, C3.2, R4.2, R5.5 (2), R6.2, R7.2, R8.2, R9.5 (2), R9.6 (2), R9.8 (2), R10.2, ROSC0.1 and 1 more in the pin evidence |

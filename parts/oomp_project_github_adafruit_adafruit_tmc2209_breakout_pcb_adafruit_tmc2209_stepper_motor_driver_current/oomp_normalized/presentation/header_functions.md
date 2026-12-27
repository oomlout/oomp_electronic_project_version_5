# Adafruit TMC2209 Stepper Motor Driver · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · Stepper control and UART

STEP, DIR, MS1, MS2 and ENABLE reach X1. PDN/UART is a single shared line. DIAG and INDEX are distinct.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | DIAG | X1.11 (DIAG) |
| 3 | DIR | D1.A, D3.C, X1.19 (DIR) |
| 10 | ENABLE | R3.2, X1.2 (ENABLE) |
| 2 | GND | C2.1, C3.1, C4.-, C5.2, C6.1, C8.2, D2.C, JP1.5, R1.1, R2.1, R3.1, R5.5 (2) and 7 more in the pin evidence |
| 8 | INDEX | X1.12 (INDEX) |
| 5 | MS1 | X1.9 (MS1) |
| 6 | MS2 | X1.10 (MS2) |
| 4 | STEP | R5.4 (1), R5.8 (2), X1.16 (STEP) |
| 9 | UART | X1.14 (PDN/UART) |
| 1 | VDD | C2.2, C3.2, R5.6 (2), SJ1.1, X1.15 (VCCIO) |

# Adafruit ADG728 1 to 8 Analog Matrix Switch · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Matrix control

SCL and SDA reach X1. A0, A1, D and reset are also exposed.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | A0 | R3.1, SJ2.1, X1.16 (A0) |
| 6 | A1 | R3.2 (1), SJ3.1, X1.15 (A1) |
| 8 | D | X1.8 (D) |
| 2 | GND | C1.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, R3.7 (2), R3.8 (2), X1.14 (GND) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R3.6 (2), X1.1 (SCL) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R3.5 (2), X1.3 (SDA) |
| 1 | VCC | C1.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), R2.1, R3.3 (1), R3.4 (1), SJ1.2, SJ2.2, SJ3.2, X1.13 (VDD) |
| 7 | ~{RESET} | R2.2, X1.2 (~{RESET}) |

## JP2 · ADG728 channels

S1 to S8 reach the switch directly. Routing depends on its programmed state.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | S1 | X1.4 (S1) |
| 2 | S2 | X1.5 (S2) |
| 3 | S3 | X1.6 (S3) |
| 4 | S4 | X1.7 (S4) |
| 5 | S5 | X1.12 (S5) |
| 6 | S6 | X1.11 (S6) |
| 7 | S7 | X1.10 (S7) |
| 8 | S8 | X1.9 (S8) |

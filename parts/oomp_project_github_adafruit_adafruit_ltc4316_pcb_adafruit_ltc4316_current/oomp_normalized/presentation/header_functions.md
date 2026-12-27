# Adafruit LTC4316 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C and control

SCL_IN/SDA_IN and SCL_OUT/SDA_OUT reach X1 alongside ENABLE and READY.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | ENABLE | R9.2, X1.5 (~{EN}) |
| 2 | GND | C1.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, R1.1, R4.1, SW1.1OFF and 3 more in the pin evidence |
| 7 | READY | X1.6 (READY) |
| 3 | SCL_IN | CONN4.4 (SCL), R3.8 (2), X1.10 (SCLI) |
| 5 | SCL_OUT | CONN3.4 (SCL), R3.3 (1), X1.9 (SCLO) |
| 4 | SDA_IN | CONN4.3 (SDA), R3.7 (2), X1.7 (SDAI) |
| 6 | SDA_OUT | CONN3.3 (SDA), R3.4 (1), X1.8 (SDAO) |
| 1 | VCC | C1.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), R2.2, R3.1, R3.2 (1), R3.5 (2), R3.6 (2), R7.2, R9.1, SJ1.2 and 1 more in the pin evidence |

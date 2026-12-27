# Adafruit INA3221 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Monitor and taps

SCL and SDA reach IC1. Three VIN pairs share shunt ends. WARNING, CRITICAL, PVALID, VPU and TC also appear.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | CRITICAL | IC1.9 (CRITICAL), R3.6 (2) |
| 2 | GND | C1.2, C2.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, IC1.3 (VSS), IC1.P$18 (VSS), IC1.P$19 (VSS) and 5 more in the pin evidence |
| 14 | PVALID | IC1.10 (PVALID), R3.8 (2) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC1.6 (SCL), R6.1 |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC1.7 (SDA), R6.2 (1) |
| 13 | TC | IC1.13 (TC), R3.7 (2) |
| 1 | VCC | A0.1, C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.4 (VDD), R3.2 (1), R3.3 (1), R3.4 (1), R6.3 (1), R6.7 (2), R6.8 (2) |
| 9 | VIN+1 | IC1.12 (VIN+1), J1.1, R5.2 |
| 7 | VIN+2 | IC1.15 (VIN+2), J2.1, R1.2 |
| 5 | VIN+3 | IC1.2 (VIN+3), J3.1, R2.2 |
| 10 | VIN-1 | IC1.11 (VIN-1), J1.2, R5.1 |
| 8 | VIN-2 | IC1.14 (VIN-2), J2.2, R1.1 |
| 6 | VIN-3 | IC1.1 (VIN-3), J3.2, R2.1 |
| 15 | VPU | IC1.16 (VPU), R3.1 |
| 11 | WARNING | IC1.8 (WARNING), R3.5 (2) |

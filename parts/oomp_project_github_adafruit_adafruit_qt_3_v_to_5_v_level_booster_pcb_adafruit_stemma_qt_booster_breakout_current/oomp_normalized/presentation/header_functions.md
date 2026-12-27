# Adafruit STEMMA QT Booster Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · 5V bus

SCL_5V and SDA_5V share the matching QT socket. Check SJ2 before use.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5.0V | C1.1, C4.1, CONN3.2 (V+), IC1.1 (5VO), JP3.2, SJ1.2, SJ2.3 |
| 3 | GND | C1.2, C4.2, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, IC1.2 (GND), JP3.3 |
| 4 | SCL_5V | CONN3.4 (SCL), Q2.6 (D), R3.8 (2) |
| 5 | SDA_5V | CONN3.3 (SDA), Q2.3 (D), R3.6 (2) |
| 1 | VCC | C5.1, CONN4.2 (V+), IC1.3 (~{SHDN}), IC1.5 (VIN), JP3.1, Q2.2 (G), Q2.5 (G), R3.2 (1), R3.4 (1), SJ2.1 |

## JP3 · LV bus

SCL_LV and SDA_LV share the matching QT socket. Check SJ2 before use.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5.0V | C1.1, C4.1, CONN3.2 (V+), IC1.1 (5VO), JP2.2, SJ1.2, SJ2.3 |
| 3 | GND | C1.2, C4.2, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, IC1.2 (GND), JP2.3 |
| 4 | SCL_LV | CONN4.4 (SCL), Q2.1 (S), R3.7 (2) |
| 5 | SDA_LV | CONN4.3 (SDA), Q2.4 (S), R3.5 (2) |
| 1 | VCC | C5.1, CONN4.2 (V+), IC1.3 (~{SHDN}), IC1.5 (VIN), JP2.1, Q2.2 (G), Q2.5 (G), R3.2 (1), R3.4 (1), SJ2.1 |

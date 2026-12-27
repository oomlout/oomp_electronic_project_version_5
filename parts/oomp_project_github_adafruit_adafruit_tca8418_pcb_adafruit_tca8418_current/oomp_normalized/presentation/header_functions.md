# Adafruit TCA8418 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, INT, R2, R3, R4, R5 and more · connects to IC1 TCA8418 / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, IC1.21 (VDD), Q2.2 (G), Q2.5 (G), R1.1, R2.1, R3.2 (1), R3.4 (1), R4.1, U2.5 (OUT) |
| 3 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, IC1.19 (GND), IC1.THERM (GND) and 2 more in the pin evidence |
| 6 | INT | IC1.24 (~{INT}), R4.2 |
| 13 | R2 | IC1.6 (ROW_2) |
| 12 | R3 | IC1.5 (ROW_3) |
| 11 | R4 | IC1.4 (ROW_4) |
| 10 | R5 | IC1.3 (ROW_5) |
| 9 | R6 | IC1.2 (ROW_6) |
| 8 | R7 | IC1.1 (ROW_7) |
| 7 | RST | D2.C |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q2.6 (D), R3.8 (2) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q2.3 (D), R3.6 (2) |
| 1 | VCC | C2.1, CONN3.2 (V+), CONN4.2 (V+), R3.1, R3.3 (1), U2.1 (IN), U2.3 (EN) |

## JP1 · Key matrix lines

Columns C0 to C9 and rows R0 and R1 reach the TCA8418. Includes ground.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | C0 | IC1.9 (COL_0) |
| 4 | C1 | IC1.10 (COL_1) |
| 5 | C2 | IC1.11 (COL_2) |
| 6 | C3 | IC1.12 (COL_3) |
| 7 | C4 | IC1.13 (COL_4) |
| 8 | C5 | IC1.14 (COL_5) |
| 9 | C6 | IC1.15 (COL_6) |
| 10 | C7 | IC1.16 (COL_7) |
| 11 | C8 | IC1.17 (COL_8) |
| 12 | C9 | IC1.18 (COL_9) |
| 13 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, IC1.19 (GND), IC1.THERM (GND) and 2 more in the pin evidence |
| 2 | R0 | IC1.8 (ROW_0) |
| 1 | R1 | IC1.7 (ROW_1) |

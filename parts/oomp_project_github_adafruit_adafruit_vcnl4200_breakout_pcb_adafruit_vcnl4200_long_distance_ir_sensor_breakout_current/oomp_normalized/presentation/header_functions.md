# Adafruit VCNL4200 Long Distance IR Sensor Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, INT, SCL, SDA, VCC · connects to IC1 VCNL4200 / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, IC1.3 (VDD), Q4.2 (G), Q4.5 (G), R7.2 (1), R7.4 (1), SJ1.2, U2.5 (OUT) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C and 3 more in the pin evidence |
| 6 | INT | IC1.8 (INT), R5.1 |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC1.10 (SCL), Q4.6 (D), R7.8 (2) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC1.9 (SDA), Q4.3 (D), R7.6 (2) |
| 1 | VCC | C2.1, C4.1, C5.1, CONN3.2 (V+), CONN4.2 (V+), Q1.2 (S), R2.2, R5.2, R7.1, R7.3 (1), U2.1 (IN), U2.3 (EN) |

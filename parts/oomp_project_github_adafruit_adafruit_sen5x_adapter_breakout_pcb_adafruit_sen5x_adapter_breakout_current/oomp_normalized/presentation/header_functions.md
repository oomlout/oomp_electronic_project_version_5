# Adafruit SEN5x Adapter Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCL, SDA, VCC · connects to CONN3 STEMMA_I2C_QT / CONN4 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C7.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT) and 4 more in the pin evidence |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R3.8 (2), X1.4 |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R3.7 (2), X1.3 |
| 1 | VCC | C2.1, C3.1, C5.1, CONN3.2 (V+), CONN4.2 (V+), IC1.3 (~{SHDN}), IC1.5 (VIN), R3.1, R3.2 (1), R3.3 (1), R3.6 (2) |

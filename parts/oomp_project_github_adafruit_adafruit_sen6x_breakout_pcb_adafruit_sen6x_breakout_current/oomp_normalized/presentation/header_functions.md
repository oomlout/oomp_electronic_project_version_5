# Adafruit SEN6x Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA, VCC · connects to CONN1 STEMMA_I2C_QT / CONN2 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C9.1, C10.1, Q2.2 (G), Q2.5 (G), R1.2 (1), R1.4 (1), SJ2.2, U2.5 (OUT), X1.1, X1.6 |
| 3 | GND | C8.2, C9.2, C10.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), D2.C, U2.2 (GND), X1.2 and 1 more in the pin evidence |
| 4 | SCL | CONN1.4 (SCL), CONN2.4 (SCL), Q2.6 (D), R1.8 (2) |
| 5 | SDA | CONN1.3 (SDA), CONN2.3 (SDA), Q2.3 (D), R1.6 (2) |
| 1 | VCC | C8.1, CONN1.2 (V+), CONN2.2 (V+), R1.1, R1.3 (1), U2.1 (IN), U2.3 (EN) |

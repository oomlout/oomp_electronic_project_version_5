# Adafruit OPT4048 XYZ Color Sensor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes ADDR, GND, INT, SCL, SDA, VCC · connects to U1 OPT4048 / CONN1 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | ADDR | R3.4 (1), SJ2.1, U1.2 (ADDR) |
| 2 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), D1.C, SJ2.2, U1.4 (GND) and 1 more in the pin evidence |
| 5 | INT | U1.7 (INT) |
| 3 | SCL | CONN1.4 (SCL), CONN2.4 (SCL), R3.7 (2), U1.5 (SCL) |
| 4 | SDA | CONN1.3 (SDA), CONN2.3 (SDA), R3.6 (2), U1.8 (SDA) |
| 1 | VCC | C2.1, CONN1.2 (V+), CONN2.2 (V+), R3.2 (1), R3.3 (1), U2.1 (IN), U2.3 (EN) |

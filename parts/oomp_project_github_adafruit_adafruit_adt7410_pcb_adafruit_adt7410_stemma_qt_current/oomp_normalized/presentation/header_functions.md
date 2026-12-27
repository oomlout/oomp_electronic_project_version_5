# Adafruit ADT7410 STEMMA QT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes CT, GND, INT, SCL, SDA, VCC · connects to U1 ADT7410 / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | CT | R5.1, U1.6 (CT) |
| 2 | GND | C1.2, C2.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, R3.3 (1), R3.4 (1), U1.7 (GND) |
| 5 | INT | R6.1, U1.5 (INT) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R3.8 (2), U1.1 (SCL) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R3.7 (2), U1.2 (SDA) |
| 1 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), R3.1, R3.2 (1), R5.2, R6.2, SJ1.2, SJ2.2, SJ3.2, U1.8 (VDD) |

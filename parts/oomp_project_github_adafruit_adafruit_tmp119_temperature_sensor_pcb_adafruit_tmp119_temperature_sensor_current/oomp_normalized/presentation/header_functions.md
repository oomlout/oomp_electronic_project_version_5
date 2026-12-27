# Adafruit TMP119 Temperature Sensor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes ADDR, GND, INT, SCL, SDA, VCC · connects to X2 TMP119 / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | ADDR | R3.8 (2), SJ1.1, X2.C1 (ADDR) |
| 2 | GND | C1.2, C2.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, R3.1, X2.B2 (VSS) |
| 5 | INT | R3.7 (2), X2.C2 (ALERT) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R3.4 (1), X2.A2 (SCL) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R3.3 (1), X2.A1 (SDA) |
| 1 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), R3.2 (1), R3.5 (2), R3.6 (2), SJ1.2, SJ2.2, X2.B1 (VDD) |

# Adafruit HTU21 D F STEMMA QT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA, VCC · connects to CONN3 STEMMA_I2C_QT / CONN4 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C5.1, C6.1, Q3.2 (G), Q3.5 (G), R5.2 (1), R5.4 (1), R6.1, U1.2 (VDD), U3.5 (OUT) |
| 3 | GND | C4.2, C5.2, C6.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, U1.5 (GND), U3.2 (GND) |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q3.6 (D), R5.8 (2) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q3.3 (D), R5.6 (2) |
| 1 | VCC | C4.1, CONN3.2 (V+), CONN4.2 (V+), R5.1, R5.3 (1), U3.1 (IN), U3.3 (EN) |

# Adafruit LTC4311 I2 C Extender · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes EN, GND, SCL, SDA, VCC · connects to IC1 LTC4311_SC70 / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | EN | IC1.3 (EN), R3.6 (2) |
| 2 | GND | C1.2, C3.2, CONN3.1 (GND), CONN4.1 (GND), D1.C, IC1.2 (GND), IC1.5 (GND) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC1.6 (BUS1), R3.2 (1) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC1.4 (BUS2), R3.1 |
| 1 | VCC | C1.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), IC1.1 (VCC), R3.3 (1), R3.4 (1), R3.7 (2), R3.8 (2) |

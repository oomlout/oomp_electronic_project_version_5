# Adafruit Qwiic Stemma QT Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCL, SDA, VCC · connects to CONN5 STEMMA_I2C_QT / R2 10K

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, CONN5.1 (GND), CONN5.MT1 (MT), CONN5.MT2 (MT), D1.C |
| 3 | SCL | CONN5.4 (SCL), R2.2 |
| 4 | SDA | CONN5.3 (SDA), R3.2 |
| 1 | VCC | C1.1, CONN5.2 (V+), SJ1.2, SJ2.2 |

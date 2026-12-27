# Adafruit TCA4307 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · I²C access

Connect a controller to the clock and data pair · Exposes EN, GND, READY, SCL_IN, SDA_IN, VCC · connects to IC1 TCA4307 / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | EN | IC1.1 (EN), R1.7 (2) |
| 5 | GND | C2.2, CONN3.1 (GND), CONN4.1 (GND), D2.C, IC1.4 (GND), JP2.2 |
| 1 | READY | IC1.5 (READY), R2.8 (2) |
| 4 | SCL_IN | CONN3.4 (SCL), IC1.3 (SCL_IN), R1.4 (1) |
| 3 | SDA_IN | CONN3.3 (SDA), IC1.6 (SDA_IN), R1.3 (1) |
| 6 | VCC | C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.8 (VCC), JP2.1, R1.2 (1), R1.5 (2), R1.6 (2), R1.8 (2), R2.1, R2.6 (2), R2.7 (2) |

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCL_OUT, SDA_OUT, VCC · connects to CONN4 STEMMA_I2C_QT / IC1 TCA4307

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C2.2, CONN3.1 (GND), CONN4.1 (GND), D2.C, IC1.4 (GND), JP3.5 |
| 3 | SCL_OUT | CONN4.4 (SCL), IC1.2 (SCL_OUT), R2.3 (1) |
| 4 | SDA_OUT | CONN4.3 (SDA), IC1.7 (SDA_OUT), R2.2 (1) |
| 1 | VCC | C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.8 (VCC), JP3.6, R1.2 (1), R1.5 (2), R1.6 (2), R1.8 (2), R2.1, R2.6 (2), R2.7 (2) |

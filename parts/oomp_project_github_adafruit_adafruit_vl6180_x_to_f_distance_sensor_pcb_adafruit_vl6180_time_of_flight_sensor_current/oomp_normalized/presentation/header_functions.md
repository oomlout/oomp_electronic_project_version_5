# Adafruit VL6180 Time of Flight Sensor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes GND, GPIO, SCL, SDA, VCC, XSHUT · connects to CONN3 STEMMA_I2C_QT / CONN4 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C4.2, C5.2, C6.2, CONN3.1 (GND), CONN4.1 (GND), D2.C, U1.12 (AVSS), U1.9 (AVSS_VCS), U3.2 (GND) |
| 5 | GPIO | R2.1, U1.1 (GPIO1) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q3.6 (D), R7.8 (2) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q3.3 (D), R7.6 (2) |
| 1 | VCC | C4.1, CONN3.2 (V+), CONN4.2 (V+), R3.2, R7.1, R7.3 (1), U3.1 (IN), U3.3 (EN) |
| 6 | XSHUT | D1.C |

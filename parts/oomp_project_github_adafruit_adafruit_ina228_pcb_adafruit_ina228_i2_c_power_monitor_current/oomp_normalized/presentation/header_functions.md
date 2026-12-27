# Adafruit INA228 I2 C Power Monitor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes ALERT, GND, SCL, SDA, VBUS, VCC, VIN+ and more · connects to IC1 INA228 / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | ALERT | IC1.3 (ALERT) |
| 2 | GND | C1.2, C2.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, IC1.7 (GND), R6.5 (2), R6.6 (2) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC1.5 (SCL), R6.1 |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC1.4 (SDA), R6.2 (1) |
| 5 | VBUS | IC1.8 (VBUS), SJ1.2, X1.2 |
| 1 | VCC | A0.1, A1.1, C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.6 (VS), R6.7 (2), R6.8 (2), R7.1 |
| 7 | VIN+ | IC1.10 (VIN+), R1.2, SJ1.1, X1.3 |
| 6 | VIN- | IC1.9 (VIN-), R1.1, X1.1 |

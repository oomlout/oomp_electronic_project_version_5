# Adafruit INA219 STEMMA QT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCL, SDA, VCC, VIN+, VIN- · connects to U1 INA219BIDCNT / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, R6.3 (1), R6.4 (1), U1.3 (GND) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R6.1, U1.5 (SCL) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R6.2 (1), U1.6 (SDA) |
| 1 | VCC | A0.1, A1.1, C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), R6.7 (2), R6.8 (2), R7.1, U1.4 (VCC) |
| 6 | VIN+ | J1.2, R5.2, U1.1 (VIN+) |
| 5 | VIN- | J1.1, R5.1, U1.2 (VIN-) |

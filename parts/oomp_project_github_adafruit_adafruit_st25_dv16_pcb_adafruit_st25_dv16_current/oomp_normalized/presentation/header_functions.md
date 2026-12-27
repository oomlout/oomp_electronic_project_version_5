# Adafruit ST25 DV16 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, GPO, SCL, SDA, VCC, VEH · connects to RF1 ST25DVXX_TSSOP / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, RF1.4 (GND) |
| 5 | GPO | RF1.7 (GPO) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R3.6 (2), RF1.6 (SCL) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R3.7 (2), RF1.5 (SDA) |
| 1 | VCC | C1.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), R3.1, R3.2 (1), R3.3 (1), RF1.8 (VCC) |
| 6 | VEH | RF1.1 (V_EH) |

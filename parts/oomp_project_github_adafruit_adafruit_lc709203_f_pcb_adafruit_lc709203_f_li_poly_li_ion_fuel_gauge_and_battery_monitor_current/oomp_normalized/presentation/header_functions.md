# Adafruit LC709203 F Li Poly Li Ion Fuel Gauge and Battery Monitor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, INT, SCL, SDA, THERM, VCC · connects to IC1 LC709203F / CONN3 STEMMA_I2C_QT

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, CONN3.1 (GND), CONN4.1 (GND), IC1.1 (TEST), IC1.2 (VSS), R3.4 (1), X1.1, X2.1 |
| 5 | INT | IC1.4 (ALARMB), R3.3 (1) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC1.8 (SCL), R3.8 (2) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC1.7 (SDA), R3.7 (2) |
| 6 | THERM | R1.2, R4.2 |
| 1 | VCC | CONN3.2 (V+), CONN4.2 (V+), R3.1, R3.2 (1), R3.6 (2), SJ1.2 |

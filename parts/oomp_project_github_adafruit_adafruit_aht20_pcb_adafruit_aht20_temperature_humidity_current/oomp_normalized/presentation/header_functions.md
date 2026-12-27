# Adafruit AHT20 Temperature & Humidity · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · AHT20 bus

SCL and SDA reach U1 and both QT ports directly. VCC feeds the sensor supply through R1.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C5.2, C6.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, U1.5 (GND) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R5.7 (2), U1.3 (SCL) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R5.6 (2), U1.4 (SDA) |
| 1 | VCC | CONN3.2 (V+), CONN4.2 (V+), R1.1, R5.2 (1), R5.3 (1), R5.4 (1), R5.5 (2), R5.8 (2) |

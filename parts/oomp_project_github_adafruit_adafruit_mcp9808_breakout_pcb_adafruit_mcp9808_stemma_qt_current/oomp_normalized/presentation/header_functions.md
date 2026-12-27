# Adafruit MCP9808 STEMMA QT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes A0, ALERT, GND, SCL, SDA, VCC · connects to IC1 MCP9808-E/MS / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | A0 | IC1.7 (A0), R2.6 (2), SJ1.1 |
| 5 | ALERT | IC1.3 (ALERT) |
| 2 | GND | C1.2, C2.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, IC1.4 (GND), R2.1, R2.2 (1) and 1 more in the pin evidence |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC1.2 (SCL), R3.6 (2) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC1.1 (SDA), R3.7 (2) |
| 1 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.8 (VDD), R3.2 (1), R3.3 (1), R3.8 (2), SJ1.2, SJ2.2, SJ3.2 |

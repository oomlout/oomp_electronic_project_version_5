# Adafruit MCP9601 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · I²C access

Connect a controller to the clock and data pair · Exposes ADDR, ALERT1, ALERT2, ALERT3, ALERT4, GND, SCL and more · connects to IC1 MCP9601 / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ADDR | IC1.P$16 (ADDR), R1.4 (1), SJ1.1, SJ2.1 |
| 5 | ALERT1 | IC1.P$11 (ALRT1) |
| 4 | ALERT2 | IC1.P$12 (ALRT2) |
| 3 | ALERT3 | IC1.P$14 (ALRT3) |
| 2 | ALERT4 | IC1.P$15 (ALRT4) |
| 8 | GND | C2.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, IC1.P$1 (GND), IC1.P$10 (GND), IC1.P$13 (GND), IC1.P$17 (GND) and 8 more in the pin evidence |
| 7 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC1.P$19 (SCL), R1.3 (1) |
| 6 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC1.P$20 (SDA), R1.2 (1) |
| 9 | VIN | C2.1, CONN3.2 (V+), CONN4.2 (V+), IC1.P$8 (VDD), R1.5 (2), R1.6 (2), R1.7 (2), R1.8 (2), R8.1 |

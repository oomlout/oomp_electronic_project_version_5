# Adafrruit PCF8523 QT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCL, SDA, SQW, VCC · connects to IC1 RTC_PCF8523T / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | B1.-, C1.2, C3.2, C4.2, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C and 1 more in the pin evidence |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC1.6 (SCL), R1.4 (1) |
| 2 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC1.5 (SDA), R1.3 (1) |
| 1 | SQW | IC1.7 (~{INT1/CLK}) |
| 5 | VCC | C3.1, CONN3.2 (V+), CONN4.2 (V+), R1.1, R1.2 (1), R1.5 (2), R1.6 (2), R1.7 (2), R3.1 |

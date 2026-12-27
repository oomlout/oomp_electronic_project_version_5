# Adafruit Stemma QT 5 Port Hub · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCL, SDA, VCC · connects to CONN1 STEMMA_I2C_QTRA / CONN2 STEMMA_I2C_QTRA

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT) and 5 more in the pin evidence |
| 3 | SCL | CONN1.4 (SCL), CONN2.4 (SCL), CONN3.4 (SCL), CONN4.4 (SCL), CONN5.4 (SCL), JP4.3 |
| 4 | SDA | CONN1.3 (SDA), CONN2.3 (SDA), CONN3.3 (SDA), CONN4.3 (SDA), CONN5.3 (SDA), JP4.4 |
| 1 | VCC | CONN1.2 (V+), CONN2.2 (V+), CONN3.2 (V+), CONN4.2 (V+), CONN5.2 (V+), JP4.1, R1.1 |

## JP4 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCL, SDA, VCC · connects to CONN1 STEMMA_I2C_QTRA / CONN2 STEMMA_I2C_QTRA

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT) and 5 more in the pin evidence |
| 3 | SCL | CONN1.4 (SCL), CONN2.4 (SCL), CONN3.4 (SCL), CONN4.4 (SCL), CONN5.4 (SCL), JP1.3 |
| 4 | SDA | CONN1.3 (SDA), CONN2.3 (SDA), CONN3.3 (SDA), CONN4.3 (SDA), CONN5.3 (SDA), JP1.4 |
| 1 | VCC | CONN1.2 (V+), CONN2.2 (V+), CONN3.2 (V+), CONN4.2 (V+), CONN5.2 (V+), JP1.1, R1.1 |

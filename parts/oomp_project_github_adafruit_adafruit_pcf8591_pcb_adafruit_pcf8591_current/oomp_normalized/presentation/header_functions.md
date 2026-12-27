# Adafruit PCF8591 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes GND, OSC, SCL, SDA, VCC · connects to CONN3 STEMMA_I2C_QT / CONN4 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.13 (AGND), IC1.8 (VSS), JP3.7, R1.1 and 4 more in the pin evidence |
| 5 | OSC | IC1.11 (OSC) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC1.10 (SCL), R1.7 (2) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC1.9 (SDA), R1.6 (2) |
| 1 | VCC | C1.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), D1.A, IC1.16 (VDD), JP3.1, R1.2 (1), R1.3 (1), R2.1, SJ1.2, SJ2.2 and 2 more in the pin evidence |

## JP3 · Analog signals

Measure or supply an analog signal · Exposes AIN0, AIN1, AIN2, AIN3, AOUT, GND, VCC

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | AIN0 | IC1.1 (AIN0) |
| 5 | AIN1 | IC1.2 (AIN1) |
| 4 | AIN2 | IC1.3 (AIN2) |
| 3 | AIN3 | IC1.4 (AIN3) |
| 2 | AOUT | IC1.15 (AOUT) |
| 7 | GND | C1.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), IC1.13 (AGND), IC1.8 (VSS), JP2.2, R1.1 and 4 more in the pin evidence |
| 1 | VCC | C1.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), D1.A, IC1.16 (VDD), JP2.1, R1.2 (1), R1.3 (1), R2.1, SJ1.2, SJ2.2 and 2 more in the pin evidence |

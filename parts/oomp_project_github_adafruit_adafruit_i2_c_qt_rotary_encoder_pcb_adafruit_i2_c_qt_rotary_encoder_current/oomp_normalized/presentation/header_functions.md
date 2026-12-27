# Adafruit I2 C QT Rotary Encoder · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, INT, SCL, SDA, VCC · connects to CONN3 STEMMA_I2C_QT / CONN4 STEMMA_I2C_QT

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, C4.1, IC1.24 (VDD), LED1.1-VDD (VDD), Q2.2 (G), Q2.5 (G), R1.2, R2.1, R6.2 (1), R6.4 (1), R7.1, U1.5 (OUT) |
| 3 | GND | C2.2, C3.2, C4.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, IC1.23 (GND), IC1.THERM (GND) and 9 more in the pin evidence |
| 6 | INT | D2.C, IC1.12 (PA15/I2C/I1/AIN7/SERCOM0.1) |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q2.6 (D), R6.6 (2) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q2.3 (D), R6.8 (2) |
| 1 | VCC | C2.1, CONN3.2 (V+), CONN4.2 (V+), R6.1, R6.3 (1), U1.1 (IN), U1.3 (EN) |

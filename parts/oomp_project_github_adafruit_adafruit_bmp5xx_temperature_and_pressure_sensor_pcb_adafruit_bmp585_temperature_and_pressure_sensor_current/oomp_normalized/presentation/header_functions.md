# Adafruit BMP585 Temperature and Pressure Sensor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access + SPI access

Exposes 3.3V, CS, GND, INT, SCK/SCL, SDI/SDA, SDO/ADR and more · connects to U2 BMP585 / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C5.1, C6.1, Q2.2 (G), Q2.5 (G), R1.2, R2.2 (1), R2.4 (1), R4.2, R5.1, U1.5 (OUT), U2.4 (VDDIO), U2.8 (VDD) |
| 7 | CS | D2.C |
| 3 | GND | C4.2, C5.2, C6.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, SJ1.2, U1.2 (GND) and 1 more in the pin evidence |
| 8 | INT | U2.5 (INT) |
| 4 | SCK/SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q2.6 (D), R2.8 (2) |
| 6 | SDI/SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q2.3 (D), R2.6 (2) |
| 5 | SDO/ADR | R4.1, SJ1.1, U2.3 (SDO) |
| 1 | VCC | C4.1, CONN3.2 (V+), CONN4.2 (V+), R2.1, R2.3 (1), U1.1 (IN), U1.3 (EN) |

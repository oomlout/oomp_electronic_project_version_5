# Adafruit LSM6DSOW 6 DoF Accelerometer and Gyroscope - STEMMA QT / Qwiic · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** LSM6DSOW value, LSM6DS3 symbol.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, CS_5V, GND, INT1, INT2, SCL, SDA and more · connects to U1 LSM6DSOW / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, Q2.2 (G), Q2.5 (G), R2.1, R2.2 (1), R2.6 (2), R3.3 (1), R3.4 (1), R3.5 (2), SJ1.2, U1.5 (VDDIO) and 2 more in the pin evidence |
| 7 | CS_5V | D2.C |
| 3 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, JP2.1, R2.4 (1) and 3 more in the pin evidence |
| 8 | INT1 | U1.4 (INT1) |
| 9 | INT2 | U1.9 (INT2) |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q2.6 (D), R3.2 (1) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q2.3 (D), R3.1 |
| 6 | SDO | R2.5 (2), SJ1.1, U1.1 (SDO) |
| 1 | VCC | C2.1, CONN3.2 (V+), CONN4.2 (V+), R3.7 (2), R3.8 (2), U2.1 (IN), U2.3 (EN) |

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCX, SDX · connects to U1 LSM6DSOW

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, JP1.3, R2.4 (1) and 3 more in the pin evidence |
| 5 | SCX | U1.3 (SCX) |
| 4 | SDX | U1.2 (SDX) |
| 2 | unconnected-(JP2-Pad2) | — |
| 3 | unconnected-(JP2-Pad3) | — |

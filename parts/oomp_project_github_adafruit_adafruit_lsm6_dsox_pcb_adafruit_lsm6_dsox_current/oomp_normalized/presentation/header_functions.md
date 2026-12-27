# Adafruit LSM6 DSOX · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, CS_5V, GND, INT1, INT2, SCL, SDA and more · connects to U$2 LSM6DSOX / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, Q2.2 (G), Q2.5 (G), R2.1, R2.2 (1), R2.6 (2), R3.3 (1), R3.4 (1), R3.5 (2), SJ1.2, U$2.5 (VDDIO) and 2 more in the pin evidence |
| 7 | CS_5V | D2.C |
| 3 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN4.1 (GND), D1.C, JP2.1, R2.4 (1), U$2.6 (GND), U$2.7 (GND), U2.2 (GND) |
| 8 | INT1 | U$2.4 (INT1) |
| 9 | INT2 | U$2.9 (INT2) |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q2.6 (D), R3.2 (1) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q2.3 (D), R3.1 |
| 6 | SDO | R2.5 (2), SJ1.1, U$2.1 (SDO) |
| 1 | VCC | C2.1, CONN3.2 (V+), CONN4.2 (V+), R3.7 (2), R3.8 (2), U2.1 (IN), U2.3 (EN) |

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes GND, OCS_AUX, SCX, SDO_AUX, SDX · connects to U$2 LSM6DSOX

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN4.1 (GND), D1.C, JP1.3, R2.4 (1), U$2.6 (GND), U$2.7 (GND), U2.2 (GND) |
| 3 | OCS_AUX | U$2.10 (OCS_AUX) |
| 5 | SCX | U$2.3 (SCX) |
| 2 | SDO_AUX | U$2.11 (SDO_AUX) |
| 4 | SDX | U$2.2 (SDX) |

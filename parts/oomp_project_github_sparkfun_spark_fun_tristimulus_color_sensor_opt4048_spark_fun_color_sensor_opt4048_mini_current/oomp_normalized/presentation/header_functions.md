# Spark Fun Color Sensor OPT4048 Mini · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, INT, SCL, SDA · connects to U1 OPT4048 / J4 QWIIC_RIGHT_ANGLE

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, I2C_PU0.2, J4.2, J5.2, R4.2, R7.2, R8.2, U1.P1 (VDD) |
| 1 | GND | C2.2, J4.1, J5.1, LED0.1, U1.P4 (GND), UNK0X44.2 |
| 5 | INT | R7.1, U1.P7 (INT) |
| 4 | SCL | J4.4, J5.4, R1.1, U1.P5 (SCL) |
| 3 | SDA | J4.3, J5.3, R2.1, U1.P8 (SDA), UNK0X46.2 |

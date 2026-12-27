# Spark Fun Qwiic Barometer LPS28 DFW · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, ADR, GND, INT, SCL, SDA · connects to U1 LPS28DFW / J1 QWIIC_RIGHT_ANGLE

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, I2C0.2, J1.2, J2.2, PWR0.2, R3.2, U1.6 (VDD) |
| 5 | ADR | ADR0.2, U1.2 (SA0) |
| 1 | GND | C1.2, J1.1, J2.1, R4.1, R5.1, U1.5 (GND), U1.7 (LID) |
| 6 | INT | U1.4 (INT) |
| 4 | SCL | J1.4, J2.4, R1.1, U1.3 (SCL) |
| 3 | SDA | J1.3, J2.3, R2.2, U1.1 (SDA) |

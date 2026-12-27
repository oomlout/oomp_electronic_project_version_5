# SGP30 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J2 QWIIC_RIGHT_ANGLE / J4 QWIIC_RIGHT_ANGLE

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, I2C0.2, J2.2, J4.2, PWR0.2, U2.1 (IN), U2.3 (EN) |
| 1 | GND | C1.2, C2.2, C4.2, D1.C, J2.1, J4.1, U2.2 (GND), U3.2 (VSS), U3.4 (R), U3.DIEPAD |
| 4 | SCL | J2.4, J4.4, Q2.3 (D), R7.1 |
| 3 | SDA | J2.3, J4.3, Q1.3 (D), R1.1 |

# SHTC3 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · SHTC3 bus

SDA and SCL on 3 and 4 reach both Qwiic ports. R2 and R1 lead to I2C0 on the 3.3V rail.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, I2C0.2, J2.2, J4.2, PWRLED0.2, U1.1 (VDD) |
| 1 | GND | C1.2, D1.C, J2.1, J4.1, U1.4 (VSS), U1.5 (VSS) |
| 4 | SCL | J2.4, J4.4, R1.1, U1.2 (SCL) |
| 3 | SDA | J2.3, J4.3, R2.1, U1.3 (SDA) |

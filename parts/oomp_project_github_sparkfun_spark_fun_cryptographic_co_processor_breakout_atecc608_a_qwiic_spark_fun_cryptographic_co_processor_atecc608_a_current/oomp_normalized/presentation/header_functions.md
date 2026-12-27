# Spark Fun Cryptographic Co processor ATECC608 A · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to U1 ATECC608A / J1 QWIIC

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, I2C0.2, J1.2, J2.2, LED0.2, U1.8 (VCC), U1.8S (VCC) |
| 1 | GND | C1.2, D1.C, J1.1, J2.1, U1.4 (GND), U1.4S (GND), U1.P (CPAD) |
| 4 | SCL | J1.4, J2.4, R2.1, U1.6 (SCL), U1.6S (SCL) |
| 3 | SDA | J1.3, J2.3, R1.1, U1.5 (SDA), U1.5S (SDA) |

# Qwiic UV Sensor VEML6075 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J2 QWIIC_CONNECTORJS-1MM / J4 QWIIC_CONNECTORJS-1MM

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C4.1, J2.2, J4.2, JP1.2, R3.2, U1.4 (VDD) |
| 1 | GND | C4.2, D1.C, J2.1, J4.1, U1.1 (GND) |
| 4 | SCL | J2.4, J4.4, R2.1, U1.3 (SCL) |
| 3 | SDA | J2.3, J4.3, R1.1, U1.2 (SDA) |

# SparkFun Ambient Light Sensor - VEML7700 (Qwiic) · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J3 Qwiic_RA / J5 Qwiic_RA

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | J3.2 (Pin_2), J5.2 (Pin_2), JP1.2 (B), JP2.2 (B), R1.2 |
| 1 | GND | C1.2, C2.2, D1.1 (K), J3.1 (Pin_1), J5.1 (Pin_1), U1.3 (GND) |
| 4 | SCL | J3.4 (Pin_4), J5.4 (Pin_4), R2.1, U1.1 (SCL) |
| 3 | SDA | J3.3 (Pin_3), J5.3 (Pin_3), R6.2, U1.4 (SDA) |

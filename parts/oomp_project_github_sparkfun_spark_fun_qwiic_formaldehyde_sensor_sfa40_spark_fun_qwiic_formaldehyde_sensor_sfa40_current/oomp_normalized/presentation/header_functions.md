# SparkFun Formaldehyde Sensor - SFA40 (Qwiic) · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J1 Qwiic_RA / J2 Qwiic_RA

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C5.1, J1.2 (Pin_2), J2.2 (Pin_2), JP1.2 (B), JP2.2 (B), U3.1 (VDD) |
| 1 | GND | C5.2, D1.1 (K), J1.1 (Pin_1), J2.1 (Pin_1), U3.2 (GND), U3.6 (GND) |
| 4 | SCL | J1.4 (Pin_4), J2.4 (Pin_4), R4.1, U3.3 (SCL) |
| 3 | SDA | J1.3 (Pin_3), J2.3 (Pin_3), R5.1, U3.4 (SDA) |

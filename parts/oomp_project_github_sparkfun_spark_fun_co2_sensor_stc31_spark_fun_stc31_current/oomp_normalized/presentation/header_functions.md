# SparkFun CO2 Sensor - STC31 (Qwiic) · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J3 Qwiic_RA / J5 Qwiic_RA

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, J3.2 (Pin_2), J5.2 (Pin_2), JP1.2 (B), JP2.2 (B), R1.1, R4.1, R5.1, U3.6 (VDD), U4.1 (VDD) |
| 1 | GND | C1.2, C3.2, D1.1 (K), J3.1 (Pin_1), J5.1 (Pin_1), U3.1 (GND), U3.11 (GND), U3.5 (GND), U3.9 (GND), U4.4 (VSS) |
| 4 | SCL | J3.4 (Pin_4), J5.4 (Pin_4), R2.1, U3.4 (SCL), U4.2 (SCL) |
| 3 | SDA | J3.3 (Pin_3), J5.3 (Pin_3), R3.1, U3.7 (SDA), U4.3 (SDA) |

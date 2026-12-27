# Spark Fun Refrigerator Gas Sensor ZMOD4450 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J2 QWIIC_RIGHT_ANGLE / J4 QWIIC_RIGHT_ANGLE

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, I2C0.2, J2.2, J4.2, PWRLED0.2, R3.2, U1.10 (VDD), U1.12 (VDD), U1.5 (VDD) |
| 1 | GND | C1.2, D1.C, J2.1, J4.1, U1.6 (GND), U1.7 (GND), U1.9 (GND) |
| 4 | SCL | J2.4, J4.4, R2.1, U1.1 (SCL) |
| 3 | SDA | J2.3, J4.3, R1.1, U1.2 (SDA) |

## J3 · Control and status

Use the control or status pins · Exposes INT, ~{RST} · connects to U1 ZMOD4450 Refrigeration Gas Sensor

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | INT | U1.3 (INT) |
| 2 | ~{RST} | R3.1, U1.11 (~{RST}) |

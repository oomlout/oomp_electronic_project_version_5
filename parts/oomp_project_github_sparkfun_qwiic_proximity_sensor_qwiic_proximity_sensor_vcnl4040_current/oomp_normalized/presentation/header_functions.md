# Qwiic Proximity Sensor VCNL4040 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J2 QWIIC_CONNECTORJS-1MM / J4 QWIIC_CONNECTORJS-1MM

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C4.1, I2C0.2, J2.2, J4.2, JP9.2, R3.2, U2.3 (VDD), U2.4 (ANODE) |
| 1 | GND | C1.2, C4.2, D1.C, J2.1, J4.1, U2.1 (GND) |
| 4 | SCL | J2.4, J4.4, R5.1, U2.8 (SCL) |
| 3 | SDA | J2.3, J4.3, R4.1, U2.7 (SDA) |

## J5 · Control and status

Use the control or status pins · Exposes ~{INT} · connects to U2 VCNL4040

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{INT} | R1.1, U2.6 (INT) |

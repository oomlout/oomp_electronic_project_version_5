# Qwiic Accelerometer MMA8452 Q · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J5 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J2 QWIIC_CONNECTORJS-1MM / J4 QWIIC_CONNECTORJS-1MM

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C4.1, C5.1, J2.2, J4.2, JP7.2, R2.2, U2.1 (VDDIO), U2.14 (VDD) |
| 1 | GND | C1.2, C4.2, C5.2, J2.1, J4.1, SJ1.1, U2.10 (GND), U2.12 (GND), U2.5 (GND) |
| 4 | SCL | J2.4, J4.4, R4.1, U2.4 (SCL) |
| 3 | SDA | J2.3, J4.3, R5.1, U2.6 (SDA) |

## J1 · Control and status

Use the control or status pins · Exposes INT1, INT2 · connects to U2 MMA8452Q

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | INT1 | U2.11 (INT1) |
| 2 | INT2 | U2.9 (INT2) |

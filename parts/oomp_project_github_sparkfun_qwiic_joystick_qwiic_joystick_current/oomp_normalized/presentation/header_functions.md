# Qwiic Joystick · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J1 QWIIC_CONNECTORJS-1MM / J4 QWIIC_CONNECTORJS-1MM

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C4.1, J1.2, J4.2, J6.2, JP7.2, R6.2, R8.1, S1.H1 (H+), S1.V1 (V+), U2.8 (VCC) |
| 4 | GND | C4.2, D1.C, J1.1, J4.1, J6.6, S1.B2A (SEL-), S1.H3 (H-), S1.V3 (V-), U2.4 (GND) |
| 1 | SCL | J1.4, J4.4, J6.3, R1.1, U2.7 (PB2) |
| 2 | SDA | J1.3, J4.3, J6.4, R7.1, U2.5 (PB0) |

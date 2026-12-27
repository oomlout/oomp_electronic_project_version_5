# AK9753 Human Movement Sensor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** AK9753 value uses AK9750 symbol.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J2 QWIIC_CONNECTORJS-1MM / J4 QWIIC_CONNECTORJS-1MM

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, J2.2, J4.2, JP1.2, JP5.2, JP7.2, JP8.2, R6.2, U2.3 (DVDD), U2.6 (PDN) |
| 1 | GND | C1.2, C4.2, J2.1, J4.1, R1.2, R3.2, U2.1 (GND), U2.2 (GND) |
| 4 | SCL | J2.4, J4.4, R4.1, U2.4 (SCL) |
| 3 | SDA | J2.3, J4.3, R5.1, U2.5 (SDA) |

## J5 · Control and status

Use the control or status pins · Exposes ~{INT} · connects to U2 AK9753

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{INT} | R2.2, U2.7 (INT) |

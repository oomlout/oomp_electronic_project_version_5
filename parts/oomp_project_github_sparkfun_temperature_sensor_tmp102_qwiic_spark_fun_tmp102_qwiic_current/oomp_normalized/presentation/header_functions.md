# Spark Fun TMP102 Qwiic · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J1 QWIIC / J2 QWIIC

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, J1.2, J2.2, JP1.1, JP3.2, JP4.2, R5.1, U1.5 (VCC) |
| 1 | GND | C1.2, D1.C, J1.1, J2.1, JP1.3, U1.2 (GND) |
| 4 | SCL | J1.4, J2.4, JP2.1, R2.2, U1.1 (SCL) |
| 3 | SDA | J1.3, J2.3, JP2.3, R1.2, U1.6 (SDA) |

## J4 · Control and status

Use the control or status pins · Exposes ~{ALERT} · connects to U1 TMP102

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{ALERT} | R5.2, U1.3 (ALERT) |

# Sparkfun TMP117 Qwiic · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J2 QWIIC_RA / J3 QWIIC_RA

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, I2C0.2, J2.2, J3.2, JP1.2, JP10.2, R2.1, U1.5 (V+) |
| 1 | GND | C1.2, D1.C, J2.1, J3.1, JP4.3, U1.2 (GND) |
| 4 | SCL | J2.4, J3.4, JP5.3, R5.1, U1.1 (SCL) |
| 3 | SDA | J2.3, J3.3, JP4.1, R4.1, U1.6 (SDA) |

## J4 · Control and status

Use the control or status pins · Exposes ~{INT} · connects to U1 TMP117

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{INT} | R3.1, U1.3 (~{INT}) |

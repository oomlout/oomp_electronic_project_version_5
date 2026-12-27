# Sparkfun AS6212 Qwiic · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J2 QWIIC_RA / J3 QWIIC_RA

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, I2C0.2, J2.2, J3.2, JP1.2, R2.1, R6.1, U2.B1 (VCC) |
| 1 | GND | C1.2, D1.C, J2.1, J3.1, JP4.3, JP11.3, U2.A1 (GND) |
| 4 | SCL | J2.4, J3.4, JP5.3, JP10.1, R5.1, U2.A3 (SCL) |
| 3 | SDA | J2.3, J3.3, JP4.1, JP11.1, R4.1, U2.B3 (SDA) |

## J4 · Control and status

Use the control or status pins · Exposes ALERT/ADD1 · connects to U2 AS6212

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ALERT/ADD1 | JP10.2, JP11.2, U2.A2 (ALERT/ADD1) |

## J5 · Sensor address bit

ADD0 exposes the address selection pin.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ADD0 | JP4.2, JP5.2, U2.B2 (ADD0) |

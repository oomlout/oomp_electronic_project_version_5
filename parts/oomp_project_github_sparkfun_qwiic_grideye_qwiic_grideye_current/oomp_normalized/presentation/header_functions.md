# Qwiic Grideye · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · Thermal array

SCL and SDA reach U2 and both side sockets. JP7 controls the bus pull-ups.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, C4.1, J2.2 (VCC), J4.2 (VCC), JP7.2, R2.2, U2.13 (VPP), U2.9 (VDD) |
| 1 | GND | C2.2, C3.2, C4.2, J2.1 (GND), J4.1 (GND), R1.1, SJ1.1, U2.6 (GND) |
| 4 | SCL | J2.4 (SCL), J4.4 (SCL), R4.1, U2.3 (SCL) |
| 3 | SDA | J2.3 (SDA), J4.3 (SDA), R5.1, U2.2 (SDA) |

## J1 · Array interrupt

INT reaches U2 directly.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | INT | U2.4 (INT) |

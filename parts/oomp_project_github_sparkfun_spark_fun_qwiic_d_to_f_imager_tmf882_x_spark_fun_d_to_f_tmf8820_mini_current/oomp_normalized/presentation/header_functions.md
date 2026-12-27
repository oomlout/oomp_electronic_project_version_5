# Spark Fun d To F TMF8820 Mini · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J6 · Range sensor

SCL and SDA reach the sensor and both Qwiic sockets. I2C0 selects the 2.2k pull-ups.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, C3.1, I2C0.2, J4.2, J5.2, LED0.2, R1.2, R2.2, U$1.P1 (VCC), U$1.P12 (VCC), U$1.P7 (VCC) |
| 1 | GND | C1.2, C2.2, C3.2, D2.C, J4.1, J5.1, U$1.P11 (GND), U$1.P2 (GND), U$1.P8 (GND) |
| 4 | SCL | J4.4, J5.4, R5.1, U$1.P5 (SCL) |
| 3 | SDA | J4.3, J5.3, R3.1, U$1.P6 (SDA) |

## J2 · Sync and alert

GPIO0/SYNC and INT reach U$1. R1 biases INT high.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GPIO0/SYNC | U$1.P3 (GPIO0) |
| 2 | ~{INT} | R1.1, U$1.P4 (~{INT}) |

## J3 · Enable and GPIO

EN and GPIO1 reach U$1. R2 biases EN high.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | EN | R2.1, U$1.P9 (EN) |
| 2 | GPIO1 | U$1.P10 (GPIO1) |

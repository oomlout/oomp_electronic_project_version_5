# Qwiic Alphanumeric Display · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · Alphanumeric I²C

SCL and SDA reach IC1, J4 and J5. Check I2C0 for pull-ups to 3.3V.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, C3.1, I2C0.2, J4.2, J5.2, L1.P$2 (2), U2.1 (CE), U2.3 (VBAT) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, IC1.1 (VSS), J4.1, J5.1, U2.2 (GND) |
| 4 | SCL | IC1.22 (SCL), J4.4, J5.4, R5.1 |
| 3 | SDA | IC1.23 (SDA), J4.3, J5.3, R4.1 |

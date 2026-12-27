# Qwiic Flex Glove Controller · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · Flex ADC bus

SCL and SDA reach ADS1015 and Qwiic. Power is on J4.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | SCL | J1.4, J2.4, JP3.3, R2.1, U1.10 (SCL) |
| 1 | SDA | J1.3, J2.3, JP2.1, R1.1, U1.9 (SDA) |

## J4 · Glove power

VCC and GND supply both the analog and ADC circuits.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, J1.1, J2.1, JP2.3, R3.1, R4.1, R5.1, U1.3 (VSS), U4.4 (P$V-) |
| 2 | VCC | C1.1, D1.A, J1.2, J2.2, JP1.2, JP3.1, R6.P$2 (2), R7.P$1 (1), U1.8 (VDD), U4.8 (P$V+) |

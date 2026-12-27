# Spark Fun Qwiic Bus Midpoint · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J5 · Local bus

SCL and SDA reach U1 and the Qwiic ports. I2C0 selects pull-ups.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | BP0.1, C1.1, C2.1, C3.1, C4.1, C10.1, C11.1, C14.1, D11.A, I2C0.2, J1.2, J2.2 and 3 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C10.2, C11.2, C12.-, C14.2 and 11 more in the pin evidence |
| 4 | SCL | J1.4, J2.4, R7.1, U1.4 (SCL) |
| 3 | SDA | J1.3, J2.3, R8.1, U1.2 (SDA) |

## J4 · Buffer enable

EN goes directly to U1.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | EN | U1.3 (EN) |

## J6 · Cable pair

VCC_2 and GRN_N run to both RJ45s. HV_GND0 can link GRN_N to GND.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GRN_N | HV_GND0.2, J3.6, J7.6 |
| 1 | VCC_2 | J3.3, J7.3, PSEL0.1 |

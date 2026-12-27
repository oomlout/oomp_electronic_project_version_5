# Spark Fun Qwiic Bus Endpoint · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J8 · Local bus

SCL and SDA reach U1 and the Qwiic ports. I2C0 selects pull-ups.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, GND0.1, J1.1, J2.1, J4.1, J6.1, PWR0.1, R3.1, R6.1 and 1 more in the pin evidence |
| 4 | SCL | J1.4, J2.4, R7.1, U1.4 (SCL) |
| 3 | SDA | J1.3, J2.3, R8.1, U1.2 (SDA) |
| 2 | VCC | C1.1, C3.1, D11.A, I2C0.2, J1.2, J2.2, U1.1 (VDDA), UNK0-1.2 |

## J5 · Buffer enable

EN goes directly to U1.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | EN | U1.3 (EN) |

## J4 · Cable access

GRN_P and GRN_N reach J3 pins 3 and 6. The row also carries VCC_1 and GND.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, GND0.1, J1.1, J2.1, J6.1, J8.1, PWR0.1, R3.1, R6.1 and 1 more in the pin evidence |
| 3 | GRN_N | J3.6, J6.3 |
| 4 | GRN_P | J3.3, J6.4 |
| 2 | VCC_1 | C2.1, C4.1, J6.2, R1.2, R4.2, U1.10 (VDDB), UNK0-1.1, VCC1.1 |

## J6 · Cable access

GRN_P and GRN_N reach J3 pins 3 and 6. The row also carries VCC_1 and GND.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, GND0.1, J1.1, J2.1, J4.1, J8.1, PWR0.1, R3.1, R6.1 and 1 more in the pin evidence |
| 3 | GRN_N | J3.6, J4.3 |
| 4 | GRN_P | J3.3, J4.4 |
| 2 | VCC_1 | C2.1, C4.1, J4.2, R1.2, R4.2, U1.10 (VDDB), UNK0-1.1, VCC1.1 |

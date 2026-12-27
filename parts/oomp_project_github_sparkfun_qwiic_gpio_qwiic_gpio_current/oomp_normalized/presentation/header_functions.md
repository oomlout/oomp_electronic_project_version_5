# Qwiic GPIO · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J9 · Expander bus

SCL and SDA reach U3 and both Qwiic ports. I2C0 controls the pull-ups.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | ADR0.2, ADR1.2, ADR2.2, C4.1, I2C0.2, INT0.2, J1.1, J2.2, J4.2, J6.4, J8.4, PWR0.2 and 1 more in the pin evidence |
| 1 | GND | C4.2, D1.C, J1.4, J2.1, J4.1, J5.4, J6.1, J8.1, R1.1, R3.1, R5.1, U3.8 (GND) |
| 4 | SCL | J2.4, J4.4, R4.1, U3.14 (SCL) |
| 3 | SDA | J2.3, J4.3, R2.1, U3.15 (SDA) |

## J7 · Interrupt

INT goes to U3 and J5. R6 uses INT0 for pull-up selection.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{INT} | J5.1, R6.1, U3.13 (~{INT}) |

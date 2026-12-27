# Spark Fun MAX30101 Qwiic · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Optical bus

SCL and SDA reach Q6 and Q8 on the 3.3V side.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.1, C5.1, J3.2, J5.2, JP1.2, JP2.2, JP4.2, L1.1, U1.1 (IN), U1.3 (EN), U3.2 (EN) and 1 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, D1.C, J3.1, J5.1, R4.1 and 6 more in the pin evidence |
| 4 | SCL | J3.4, J5.4, Q6.3 (D), R15.1 |
| 3 | SDA | J3.3, J5.3, Q8.3 (D), R17.1 |

## J2 · Logic supply

1.8V reaches U2 VDD and both MOSFET gates.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 1.8V | C3.1, C4.1, C8.1, Q6.1 (G), Q8.1 (G), R14.2, R16.2, U1.5 (OUT), U2.P11 (VDD) |

## J4 · Sensor alert

INT reaches U2 and R5 toward JP2.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{INT} | R5.1, U2.P13 (~{INT}) |

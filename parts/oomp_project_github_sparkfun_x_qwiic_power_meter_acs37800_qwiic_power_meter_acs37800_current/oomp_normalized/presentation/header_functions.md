# SparkFun Power Meter - ACS37800 (Qwiic) · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Meter I²C

SDA and SCL share U1 and both Qwiic ports. Check I2C0 for pull-up bias.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, I2C0.2, J2.2, J4.2, R3.2, U1.13 (VCC) |
| 1 | GND | C1.2, J2.1, J4.1, PWR0.1, R4.1, R5.1, U1.14 (GND), VINN0.2 |
| 4 | SCL | J2.4, J4.4, R2.1, U1.11 (SCL) |
| 3 | SDA | J2.3, J4.3, R1.1, U1.12 (SDA) |

## HI0 · High sense

HI feeds R6 and the optional IP+0 link.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HI | IP+0.2, R6.1 |

## J3 · Meter I/O

U1 DIO line with a 4.7k pull-down on IO0 or IO1.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | IO0 | R4.2, U1.10 (DIO_0) |

## J5 · Meter I/O

U1 DIO line with a 4.7k pull-down on IO0 or IO1.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | IO1 | R5.2, U1.9 (DIO_1) |

## LO0 · Low sense

R8 and R9 lead to VINN. Check VINN0 before assuming a return.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(LO0-Pad1) | R8.1 |

# Spark Fun Qwiic 6 Do F BMI270 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, ADR/POCI, GND, SCL/SCK, SDA/PICO, ~{CS} · connects to U1 BMI270 / J1 QWIIC_RIGHT_ANGLE

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.2, C2.2, I2C0.2, J1.2, J2.2, PWR0.2, R5.2, R6.2, U1.5 (VDDIO), U1.8 (VDD) |
| 5 | ADR/POCI | ADR0.2, U1.1 (ADR/POCI) |
| 1 | GND | C1.1, C2.1, D1.C, J1.1, J2.1, R3.1, U1.6 (GND), U1.7 (GND) |
| 4 | SCL/SCK | J1.4, J2.4, R2.1, U1.13 (SCL/SCK) |
| 3 | SDA/PICO | J1.3, J2.3, R1.1, U1.14 (SDA/PICO) |
| 6 | ~{CS} | R6.1, U1.12 (~{CS}) |

## J3 · Control and status

Use the control or status pins · Exposes ASCX, ASDX, INT1, INT2, OSDO, ~{OCS} · connects to U1 BMI270

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | ASCX | U1.3 (ASCX) |
| 1 | ASDX | U1.2 (ASDX) |
| 3 | INT1 | U1.4 (INT1) |
| 4 | INT2 | U1.9 (INT2) |
| 6 | OSDO | U1.11 (OSDO) |
| 5 | ~{OCS} | U1.10 (~{OCS}) |

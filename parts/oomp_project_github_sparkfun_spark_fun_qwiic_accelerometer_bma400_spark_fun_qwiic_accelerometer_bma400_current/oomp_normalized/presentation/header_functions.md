# Spark Fun Qwiic Accelerometer BMA400 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, ADR/POCI, GND, SCL/SCK, SDA/PICO, ~{CS} · connects to U1 BMA400 / J1 QWIIC_RIGHT_ANGLE

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | !CS!0.2, C1.1, C2.1, I2C0.2, J1.2, J2.2, PWR0.2, R5.2, U1.3 (VDDIO), U1.7 (VDD) |
| 5 | ADR/POCI | ADR0.2, U1.1 (SDO) |
| 1 | GND | C1.2, C2.2, J1.1, J2.1, R1.1, R4.1, U1.8 (GND), U1.9 (GND) |
| 4 | SCL/SCK | J1.4, J2.4, R2.1, U1.12 (SCX) |
| 3 | SDA/PICO | J1.3, J2.3, R3.2, U1.2 (SDX) |
| 6 | ~{CS} | R6.1, U1.10 (~{CS}) |

## J4 · Control and status

Use the control or status pins · Exposes INT1, INT2 · connects to U1 BMA400

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | INT1 | U1.5 (INT1) |
| 2 | INT2 | U1.6 (INT2) |

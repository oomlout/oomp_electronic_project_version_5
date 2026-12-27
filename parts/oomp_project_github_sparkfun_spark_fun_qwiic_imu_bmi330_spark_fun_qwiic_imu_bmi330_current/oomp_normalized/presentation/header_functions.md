# SparkFun 6DoF IMU Breakout - BMI330 (Qwiic) · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA/PICO, SDO/POCI, ~{CS} · connects to U1 BMI330 / J1 Qwiic_RA

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, C4.1, J1.2 (Pin_2), J2.2 (Pin_2), JP1.2 (B), JP2.2 (B), R1.2, R2.2, U1.5 (VDDIO), U1.8 (VDD) |
| 1 | GND | C3.2, C4.2, D1.1 (K), J1.1 (Pin_1), J2.1 (Pin_1), JP4.1 (A), U1.6 (GND), U1.7 (GND) |
| 4 | SCL | J1.4 (Pin_4), J2.4 (Pin_4), R4.1, U1.13 (SCL) |
| 3 | SDA/PICO | J1.3 (Pin_3), J2.3 (Pin_3), R5.1, U1.14 (SDA) |
| 5 | SDO/POCI | JP4.2 (B), U1.1 (SDO) |
| 6 | ~{CS} | JP3.1 (A), U1.12 (~{CS}) |

## J4 · Control and status

Use the control or status pins · Exposes INT1, INT2 · connects to U1 BMI330

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | INT1 | U1.4 (INT1) |
| 2 | INT2 | U1.9 (INT2) |

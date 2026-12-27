# Spark Fun 6 Do F LSM6 DSO · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** LSM6DS0 and LSM6DSO differ in final character.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA, SDO/SA0, ~{CS} · connects to U1 LSM6DS0 / J1 QWIIC_RIGHT_ANGLE

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C4.1, I2C_PU0.2, J1.2, J2.2, L1.1, R3.2, R4.2, R5.2, U1.5 (VDDIO) |
| 6 | GND | ADDR0.1, C3.2, C4.2, J1.1, J2.1, LED0.1, SCX0.1, SDX0.1, U1.6 (GND), U1.7 (GND) |
| 3 | SCL | J1.4, J2.4, R1.1, U1.13 (SCL) |
| 4 | SDA | J1.3, J2.3, R2.1, U1.14 (SDA) |
| 2 | SDO/SA0 | ADDR0.2, U1.1 (SDO/SA0) |
| 1 | ~{CS} | R3.1, U1.12 (~{CS}) |

## JP3 · Control and status

Use the control or status pins · Exposes INT1, INT2, OCS, SCX, SDI_AUX, SDO_AUX · connects to U1 LSM6DS0

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | INT1 | U1.4 (INT1) |
| 1 | INT2 | U1.9 (INT2) |
| 3 | OCS | U1.10 (OCSX) |
| 4 | SCX | SCX0.2, U1.3 (SCX) |
| 5 | SDI_AUX | SDX0.2, U1.2 (SDIX) |
| 6 | SDO_AUX | U1.11 (SDOX) |

# Spark Fun 6 Do F LSM6 DSV16 X · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, POCI/SA0, SCL/SCLK, SDA/PICO, ~{CS} · connects to U1 LSM6DSV16X / J1 QWIIC_RIGHT_ANGLE

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C3.1, C4.1, I2C_PU0.2, J1.2, J2.2, PAD1.1, PAD2.1, R3.2, R4.2, R5.2, U1.P5 (VDD_IO), U1.P8 (VDD) |
| 6 | GND | C3.2, C4.2, C5.2, C6.2, J1.1, J2.1, LED0.1, PAD1.3, PAD2.3, R6.1, SCX0.1, SDX0.1 and 2 more in the pin evidence |
| 2 | POCI/SA0 | ADDR0.2, U1.P1 (SDO/SA0) |
| 3 | SCL/SCLK | J1.4, J2.4, R1.1, U1.P13 (SCL/SPC) |
| 4 | SDA/PICO | J1.3, J2.3, R2.1, U1.P14 (SDA/SDI) |
| 1 | ~{CS} | R3.1, U1.P12 (~{CS}) |

## JP3 · I²C access

Connect a controller to the clock and data pair · Exposes INT1, INT2, OCS, POCI_AUX, SCX/AH2/QVAR2, SDX/AH1/QVAR1 · connects to U1 LSM6DSV16X

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | INT1 | U1.P4 (INT1) |
| 1 | INT2 | U1.P9 (INT2) |
| 3 | OCS | U1.P10 (OCS_AUX) |
| 6 | POCI_AUX | U1.P11 (SDO_AUX) |
| 4 | SCX/AH2/QVAR2 | C5.1, R8.2 |
| 5 | SDX/AH1/QVAR1 | C6.1, R7.2 |

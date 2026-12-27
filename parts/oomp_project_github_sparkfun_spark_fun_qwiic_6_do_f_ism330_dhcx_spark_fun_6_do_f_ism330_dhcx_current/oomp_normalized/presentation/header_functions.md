# Spark Fun 6 Do F ISM330 DHCX · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Motion bus

Clock, SDA/PICO and POCI/SA0 share the serial interface. The select here is for U1.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C3.1, C4.1, I2C_PU0.2, J1.2, J2.2, R3.2, R4.2, R5.2, U1.P5 (VDD_IO), U1.P8 (VDD) |
| 6 | GND | C3.2, C4.2, J1.1, J2.1, LED0.1, R6.1, SCX0.1, SDX0.1, U1.P6 (GND), U1.P7 (GND) |
| 1 | POCI/SA0 | ADDR0.2, U1.P1 (SDO/SA0) |
| 3 | SCL | J1.4, J2.4, R1.1, U1.P13 (SCL) |
| 4 | SDA/PICO | J1.3, J2.3, R2.1, U1.P14 (SDA) |
| 2 | ~{CS} | R3.1, U1.P12 (~{CS}) |

## JP3 · Auxiliary port

INT1/2, OCS, PICO_AUX, POCI_AUX and SCX reach U1. Check the ground links.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | INT1 | U1.P4 (INT1) |
| 1 | INT2 | U1.P9 (INT2) |
| 3 | OCS | U1.P10 (OCS_AUX) |
| 5 | PICO_AUX | SDX0.2, U1.P2 (SDX) |
| 6 | POCI_AUX | U1.P11 (SDO_AUX) |
| 4 | SCX | SCX0.2, U1.P3 (SCX) |

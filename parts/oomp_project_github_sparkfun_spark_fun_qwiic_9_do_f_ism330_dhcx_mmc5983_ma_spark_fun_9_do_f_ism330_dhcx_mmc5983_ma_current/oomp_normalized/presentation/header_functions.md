# Spark Fun 9 Do F ISM330 DHCX MMC5983 MA · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Motion bus

Clock, SDA/PICO and POCI/SA0 share the serial interface. The select here is for U1.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 3.3V | C1.1, C3.1, C4.1, I2C_PU0.2, J1.2, J2.2, R3.2, R4.2, R5.2, R7.2, U1.P5 (VDD_IO), U1.P8 (VDD) and 2 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, C4.2, J1.1, J2.1, LED0.1, R6.1, SCX0.1, SDX0.1, U1.P6 (GND), U1.P7 (GND) and 2 more in the pin evidence |
| 1 | POCI/SA0 | U1.P1 (SDO/SA0), U2.5 (SDO), UNK6DOF_ADDR0.2 |
| 3 | SCL/SCK | J1.4, J2.4, R1.1, U1.P13 (SCL), U2.1 (SCL/SCK) |
| 4 | SDA/PICO | J1.3, J2.3, R2.1, U1.P14 (SDA/SDI/SDO), U2.16 (SDA/SDI) |
| 2 | ~{ISM_CS} | R3.1, U1.P12 (~{CS}) |

## JP3 · Auxiliary port

ISM interrupts, MAG_INT and MAG_CS share the row with SCX and SDX.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ISM_INT1 | U1.P4 (INT1) |
| 2 | ISM_INT2 | U1.P9 (INT2) |
| 3 | MAG_INT | U2.15 (INT) |
| 6 | SCX | SCX0.2, U1.P3 (SCX) |
| 5 | SDX | SDX0.2, U1.P2 (SDX) |
| 4 | ~{MAG_CS} | R7.1, U2.4 (~{SPI_CS}) |

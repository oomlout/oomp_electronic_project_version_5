# Adafuit 9 DOF · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** L3GD20 value uses GYRO_L3G2400D symbol.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, GYR_INT, GYR_RDY, LSM_DRDY, LSM_INT1, LSM_INT2 and more · connects to U2 LSM303DLHC / U1 L3GD20

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, C5.1, C8.1, Q1.1 (G), Q2.1 (G), R1.1, R2.1, R4.2, R5.2, U1.P$1 (VDDIO), U1.P$16 (VDD), U2.1 (VDDIO) and 2 more in the pin evidence |
| 3 | GND | C1.1, C3.2, C5.2, C6.2, C8.2, C9.2, R3.1, U1.P$10 (RSVRD3(GND)), U1.P$11 (RSVRD4(GND)), U1.P$12 (RSVRD5(GND)), U1.P$13 (GND), U1.P$15 (RSVRD6(VDD)) and 6 more in the pin evidence |
| 6 | GYR_INT | U1.P$7 (INT1) |
| 7 | GYR_RDY | U1.P$6 (DRDY/INT2) |
| 10 | LSM_DRDY | U2.9 (DRDY) |
| 8 | LSM_INT1 | U2.5 (INT1) |
| 9 | LSM_INT2 | U2.4 (INT2) |
| 4 | SCL_5V | Q2.3 (D), R7.1 |
| 5 | SDA_5V | Q1.3 (D), R6.1 |
| 1 | VIN | C9.1, R6.2, R7.2, U4.1 (IN), U4.3 (EN) |

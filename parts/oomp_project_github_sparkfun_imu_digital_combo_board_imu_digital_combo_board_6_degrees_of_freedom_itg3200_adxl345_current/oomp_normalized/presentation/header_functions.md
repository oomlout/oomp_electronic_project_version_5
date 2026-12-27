# IMU Digital Combo Board 6 Degrees of Freedom ITG3200 ADXL345 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, INT0, INT1, SCL, SDA · connects to U3 ITG-32001:1 / U1 ADXL3451:1

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C2.1, C3.1, R1.2, R2.2, U1.1 (VDD), U1.6 (VSS), U1.7 (CS), U3.13 (VDD), U3.8 (VLOGIC) |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, U1.12 (SDO), U1.2 (GND), U1.4 (GND), U1.5 (GND), U3.1 (CLKIN), U3.11 (RESV-G), U3.18 (GND) and 1 more in the pin evidence |
| 6 | INT0 | U3.12 (INT) |
| 5 | INT1 | U1.8 (INT1) |
| 4 | SCL | R2.1, U1.14 (SCL), U3.23 (SCL) |
| 3 | SDA | R1.1, U1.13 (SDA), U3.24 (SDA) |

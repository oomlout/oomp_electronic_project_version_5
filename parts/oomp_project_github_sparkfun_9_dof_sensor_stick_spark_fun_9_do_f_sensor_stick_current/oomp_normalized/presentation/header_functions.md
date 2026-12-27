# Spark Fun 9 Do F Sensor Stick · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCL, SDA, VDD · connects to U1 LSM9DS1 / R1 4.7K

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, JP2.1, JP3.1, U1.14 (RES), U1.15 (RES), U1.16 (RES), U1.17 (RES), U1.18 (RES) and 2 more in the pin evidence |
| 4 | SCL | R1.1, U1.2 (SCL/SPC) |
| 3 | SDA | R2.1, U1.4 (SDA/SDI/SDO) |
| 2 | VDD | C1.1, C2.1, C3.1, JP1.2, JP2.3, JP3.3, U1.1 (VDDIO), U1.22 (VDD), U1.23 (VDD), U1.3 (VDDIO), U1.7 (CS_A/G), U1.8 (CS_M) |

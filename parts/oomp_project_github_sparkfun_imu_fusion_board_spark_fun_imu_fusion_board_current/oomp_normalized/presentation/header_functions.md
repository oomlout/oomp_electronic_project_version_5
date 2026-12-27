# Spark Fun IMU Fusion Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP8 · I²C access

Connect a controller to the clock and data pair · Exposes ACCEL_INT1, ACCEL_INT2, GND, IMU_INT, SCL, SDA, VIN · connects to U1 IMU3000 / U2 ADXL345

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | ACCEL_INT1 | U2.8 (INT1) |
| 7 | ACCEL_INT2 | U2.9 (INT2) |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.C (-), C9.C (-), C10.2, U1.11 (GND), U1.18 (GND) and 6 more in the pin evidence |
| 5 | IMU_INT | U1.12 (INT) |
| 4 | SCL | R2.1, U1.23 (SCL) |
| 3 | SDA | R1.1, U1.24 (SDA) |
| 1 | VIN | C8.A (+), C10.1, U3.1 (IN), U3.3 (EN) |

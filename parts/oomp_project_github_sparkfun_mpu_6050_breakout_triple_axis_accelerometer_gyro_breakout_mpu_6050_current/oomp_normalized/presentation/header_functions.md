# Triple Axis Accelerometer Gyro Breakout MPU 6050 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP6 · I²C access

Connect a controller to the clock and data pair · Exposes AUX_SCL, AUX_SDA, CLKIN, FSYNC, GND, INT, SCL and more · connects to U1 MPU-6050-1 / R1 10k

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | AUX_SCL | U1.7 (AUX_CL) |
| 1 | AUX_SDA | U1.6 (AUX_DA) |
| 3 | CLKIN | SJ2.2, U1.1 (CLKIN) |
| 7 | FSYNC | SJ3.2, U1.11 (FSYNC) |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, SJ1.3, SJ2.1, SJ3.1, U1.18 (GND) |
| 8 | INT | U1.12 (INT) |
| 6 | SCL | R1.1, U1.23 (SCL) |
| 5 | SDA | R2.1, U1.24 (SDA) |
| 10 | VCC | C3.1, R1.2, R2.2, SJ1.1, U1.13 (VDD) |
| 4 | VIO | C4.1, U1.8 (VLOGIC) |

# Adafruit MPU6050 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, INT, SCL, SDA, VCC · connects to CONN3 STEMMA_I2C_QT / CONN4 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C6.1, C7.1, Q2.2 (G), Q2.5 (G), R3.2 (1), R3.4 (1), R4.1, SJ3.1, U1.13 (VDD), U1.8 (VLOGIC), U3.5 (OUT) |
| 3 | GND | C1.2, C2.2, C5.2, C6.2, C7.2, CONN3.1 (GND), CONN4.1 (GND), D1.C, JP2.6, R2.2, SJ1.1, SJ2.1 and 3 more in the pin evidence |
| 6 | INT | U1.12 (INT) |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q2.6 (D), R3.8 (2) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q2.3 (D), R3.6 (2) |
| 1 | VCC | C5.1, CONN3.2 (V+), CONN4.2 (V+), R3.1, R3.3 (1), U3.1 (IN), U3.3 (EN) |

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes AD0, CLKIN, FSYNC_IN, GND, SCL_EXT, SDA_EXT · connects to U1 MPU-6050

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | AD0 | R2.1, SJ3.2, U1.9 (AD0) |
| 5 | CLKIN | SJ1.2, U1.1 (CLKIN) |
| 2 | FSYNC_IN | SJ2.2, U1.11 (FSYNC) |
| 6 | GND | C1.2, C2.2, C5.2, C6.2, C7.2, CONN3.1 (GND), CONN4.1 (GND), D1.C, JP3.3, R2.2, SJ1.1, SJ2.1 and 3 more in the pin evidence |
| 3 | SCL_EXT | U1.7 (AUX_CL) |
| 4 | SDA_EXT | U1.6 (AUX_DA) |

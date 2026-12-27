# Qwiic MLX90393 Magnetometer · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, INT, SCL, SDA, TRIG · connects to U1 MLX90393_MAGNETOMETER / J2 CONN_06NO_SILK_FEMALE_PTH

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C4.1, J2.2, J3.2, J4.2, SJ1.2, SJ2.2, SJ3.1, SJ4.1, U1.15 (VDD), U1.8 (VDDIO) |
| 1 | GND | C1.2, C4.2, J2.1, J3.1, J4.1, SJ3.3, SJ4.3, U1.13 (GND) |
| 5 | INT | U1.1 (INT) |
| 4 | SCL | J2.3, J3.4, J4.4, R1.1, U1.3 (SCL/SCLK) |
| 3 | SDA | J2.5, J3.3, J4.3, R2.1, U1.5 (SDA/MOSI) |
| 6 | TRIG | U1.7 (INT/TRIG) |

## J2 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, CS, GND, MISO, SCL, SDA · connects to U1 MLX90393_MAGNETOMETER / J1 CONN_06NO_SILK_FEMALE_PTH

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C4.1, J1.2, J3.2, J4.2, SJ1.2, SJ2.2, SJ3.1, SJ4.1, U1.15 (VDD), U1.8 (VDDIO) |
| 6 | CS | SJ1.1, U1.2 (SENB/CS) |
| 1 | GND | C1.2, C4.2, J1.1, J3.1, J4.1, SJ3.3, SJ4.3, U1.13 (GND) |
| 4 | MISO | U1.6 (MISO) |
| 3 | SCL | J1.4, J3.4, J4.4, R1.1, U1.3 (SCL/SCLK) |
| 5 | SDA | J1.3, J3.3, J4.3, R2.1, U1.5 (SDA/MOSI) |

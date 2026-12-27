# Adafruit LIS3MDL + LSM6DS33 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, INTM, SCL, SDA, VCC · connects to CONN3 STEMMA_I2C_QT / CONN4 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, C5.1, IC1.10 (CS), IC1.5 (VDD), IC1.6 (VDDIO), IC2.1 (VDDIO), IC2.16 (VDD), IC2.5 (CS), Q2.2 (G), Q2.5 (G), R1.1 and 5 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C and 13 more in the pin evidence |
| 6 | INTM | IC1.7 (INT) |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q2.6 (D), R3.8 (2) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q2.3 (D), R3.6 (2) |
| 1 | VCC | C2.1, CONN3.2 (V+), CONN4.2 (V+), R3.1, R3.3 (1), U2.1 (IN), U2.3 (EN) |

## JP1 · Control and status

Use the control or status pins · Exposes ADAG, ADM, DRDY, INT1 · connects to IC2 LSM6DS33 / IC1 LIS3MDL

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header/mode`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | ADAG | IC2.4 (SDO), R1.7 (2), SJ2.1 |
| 2 | ADM | IC1.9 (SDO), R1.6 (2), SJ1.1 |
| 1 | DRDY | IC1.8 (DRDY) |
| 3 | INT1 | IC2.7 (INT1) |

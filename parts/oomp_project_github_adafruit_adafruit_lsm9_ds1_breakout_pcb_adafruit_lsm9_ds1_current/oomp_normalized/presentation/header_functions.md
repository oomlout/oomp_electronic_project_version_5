# Adafruit LSM9 DS1 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, CS_AG_5V, CS_M_5V, GND, SCL, SDA, SDO_AG and more · connects to CONN3 STEMMA_I2C_QT / CONN4 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | 3.3V | C1.1, C3.1, IC1.1 (VDDIO), IC1.22 (VDD), IC1.23 (VDD), IC1.3 (VDDIO), Q2.2 (G), Q2.5 (G), R1.1, R2.5 (2), R2.6 (2), R2.7 (2) and 5 more in the pin evidence |
| 4 | CS_AG_5V | D3.C |
| 3 | CS_M_5V | D2.C |
| 7 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C and 8 more in the pin evidence |
| 6 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q2.6 (D), R3.8 (2) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q2.3 (D), R3.6 (2) |
| 2 | SDO_AG | IC1.5 (SDO_A/G), R2.4 (1) |
| 1 | SDO_M | IC1.6 (SDO_M), R2.3 (1) |
| 9 | VCC | C2.1, CONN3.2 (V+), CONN4.2 (V+), R3.1, R3.3 (1), U2.1 (IN), U2.3 (EN) |

## JP2 · Control and status

Use the control or status pins · Exposes DEN_5V, DRDY_M, INT1_AG, INT2_AG, INT_M · connects to IC1 LSM9DS1

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DEN_5V | D4.C |
| 5 | DRDY_M | IC1.9 (DRDY_M) |
| 3 | INT1_AG | IC1.11 (INT1_A/G) |
| 2 | INT2_AG | IC1.12 (INT2_A/G) |
| 4 | INT_M | IC1.10 (INT_M) |

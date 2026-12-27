# Adafruit MLX90393 QT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, INT_3V, SCL, SDA, VCC · connects to CONN3 STEMMA_I2C_QT / CONN4 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C4.1, C5.1, Q2.2 (G), Q2.5 (G), R2.5 (2), R2.8 (2), R3.2 (1), R3.4 (1), SJ1.1, SJ2.1, U1.15 (VDD), U1.8 (VDDIO) and 1 more in the pin evidence |
| 3 | GND | C3.2, C4.2, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D2.C, JP4.6, R2.2 (1) and 3 more in the pin evidence |
| 6 | INT_3V | U1.1 (INT) |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q2.6 (D), R3.8 (2) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q2.3 (D), R3.6 (2) |
| 1 | VCC | C3.1, CONN3.2 (V+), CONN4.2 (V+), R3.1, R3.3 (1), U3.1 (IN), U3.3 (EN) |

## JP4 · Control and status

Use the control or status pins · Exposes A0_3V, A1_3V, GND, INT/TRIG_3V, MISO_3V, SENB · connects to U1 MLX90393

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0_3V | R2.6 (2), SJ2.2, U1.12 (A0) |
| 2 | A1_3V | R2.7 (2), SJ1.2, U1.11 (A1) |
| 6 | GND | C3.2, C4.2, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D2.C, JP1.3, R2.2 (1) and 3 more in the pin evidence |
| 4 | INT/TRIG_3V | U1.7 (INT/TRIG) |
| 5 | MISO_3V | U1.6 (MISO) |
| 3 | SENB | D1.C |

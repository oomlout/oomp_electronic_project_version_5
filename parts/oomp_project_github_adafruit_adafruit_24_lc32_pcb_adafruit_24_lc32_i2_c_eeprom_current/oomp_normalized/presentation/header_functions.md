# Adafruit 24 LC32 I2 C EEPROM · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA, VCC, WP · connects to CONN3 STEMMA_I2C_QT / CONN4 STEMMA_I2C_QT

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, JP3.4, Q2.2 (G), Q2.5 (G), R1.5 (2), R3.2 (1), R3.4 (1), SJ1.2, SJ2.2, SJ3.2, U1.8 (VCC) and 2 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, R1.6 (2), R1.7 (2) and 4 more in the pin evidence |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q2.6 (D), R3.8 (2) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q2.3 (D), R3.6 (2) |
| 1 | VCC | C2.1, CONN3.2 (V+), CONN4.2 (V+), R3.1, R3.3 (1), U2.1 (IN), U2.3 (EN) |
| 6 | WP | U1.7 (WP), U3.7 (WP) |

## JP3 · EEPROM address selection

A0, A1 and A2 expose EEPROM address settings alongside 3.3V.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C1.1, C3.1, JP1.2, Q2.2 (G), Q2.5 (G), R1.5 (2), R3.2 (1), R3.4 (1), SJ1.2, SJ2.2, SJ3.2, U1.8 (VCC) and 2 more in the pin evidence |
| 3 | A0 | R1.3 (1), SJ3.1, U1.1 (A0), U3.1 (A0) |
| 2 | A1 | R1.2 (1), SJ2.1, U1.2 (A1), U3.2 (A1) |
| 1 | A2 | R1.1, SJ1.1, U1.3 (A2), U3.3 (A2) |

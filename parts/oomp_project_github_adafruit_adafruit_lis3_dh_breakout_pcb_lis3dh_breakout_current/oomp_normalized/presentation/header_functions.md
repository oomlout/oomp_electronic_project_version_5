# LIS3DH Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, INT1, SCL, SDA, VCC · connects to CONN3 STEMMA_I2C_QT / CONN4 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, Q2.2 (G), Q2.5 (G), R1.1, R1.5 (2), R1.7 (2), R1.8 (2), R3.2 (1), R3.4 (1), SJ1.1, U1.1 (VDDIO) and 2 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN4.1 (GND), D1.C, R1.6 (2), U1.10 (RES(GND)), U1.12 (GND), U1.5 (GND), U2.2 (GND) |
| 6 | INT1 | U1.11 (INT1) |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q2.6 (D), R3.8 (2) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q2.3 (D), R3.6 (2) |
| 1 | VCC | C2.1, CONN3.2 (V+), CONN4.2 (V+), R3.1, R3.3 (1), U2.1 (IN), U2.3 (EN) |

## JP2 · Analog signals

Measure or supply an analog signal · Exposes ADC1, ADC2, ADC3, CS, INT2, SDO · connects to U1 LIS3DHTR

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | ADC1 | U1.16 (ADC1) |
| 4 | ADC2 | U1.15 (ADC2) |
| 5 | ADC3 | U1.13 (ADC3) |
| 1 | CS | D2.C |
| 6 | INT2 | U1.9 (INT2) |
| 2 | SDO | R1.3 (1), SJ1.2, U1.7 (SDO) |

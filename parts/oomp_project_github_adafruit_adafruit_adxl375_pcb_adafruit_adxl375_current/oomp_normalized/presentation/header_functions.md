# Adafruit ADXL375 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Device identity disagreement ADXL375 / ADXL343

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, INT1, SCL, SDA/SDIO, VCC · connects to CONN3 STEMMA_I2C_QT / CONN4 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, Q2.2 (G), Q2.5 (G), R1.1, R1.2 (1), R3.2 (1), R3.4 (1), U1.1 (VDD(I/O)), U1.6 (VIN), U2.5 (OUT) |
| 3 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, JP2.1, R1.4 (1) and 4 more in the pin evidence |
| 6 | INT1 | U1.8 (INT1) |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q2.6 (D), R3.8 (2) |
| 5 | SDA/SDIO | CONN3.3 (SDA), CONN4.3 (SDA), Q2.3 (D), R3.6 (2) |
| 1 | VCC | C2.1, CONN3.2 (V+), CONN4.2 (V+), R3.1, R3.3 (1), U2.1 (IN), U2.3 (EN) |

## JP2 · Sensor mode and interrupt

CS and SDO expose interface selection and serial data out alongside interrupt INT2 and GND.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | CS | D2.C |
| 1 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, JP1.3, R1.4 (1) and 4 more in the pin evidence |
| 2 | INT2 | U1.9 (INT2) |
| 3 | SDO | R1.5 (2), U1.12 (ADDR/SDO) |

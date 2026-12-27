# Adafruit SGP41 Gas Sensor Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** SGP41 value uses SGP30 symbol.

## JP3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA, VCC · connects to CONN3 STEMMA_I2C_QT / CONN4 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C5.1, Q2.2 (G), Q2.5 (G), R1.2, R2.1, R3.2 (1), R3.4 (1), U1.5 (OUT), X1.5 (VDDH) |
| 3 | GND | C4.2, C5.2, C6.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, U1.2 (GND), X1.2 (VSS) and 2 more in the pin evidence |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q2.6 (D), R3.8 (2) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q2.3 (D), R3.6 (2) |
| 1 | VCC | C4.1, CONN3.2 (V+), CONN4.2 (V+), R3.1, R3.3 (1), U1.1 (IN), U1.3 (EN) |

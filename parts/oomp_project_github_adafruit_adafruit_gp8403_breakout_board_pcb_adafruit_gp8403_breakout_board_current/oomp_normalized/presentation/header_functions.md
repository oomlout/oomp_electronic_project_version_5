# Adafruit GP8403 Breakout Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCL, SDA, VCC, VOUT0, VOUT1 · connects to CONN3 STEMMA_I2C_QT / CONN4 STEMMA_I2C_QT

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT) and 11 more in the pin evidence |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R1.2, U1.1 (SCLK) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R2.2, U1.2 (SDA) |
| 1 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), L1.P$1 (1), R1.1, R2.1, R8.2, SJ1.2, SJ2.2, SJ3.2, U3.4 (SHDN) and 1 more in the pin evidence |
| 5 | VOUT0 | C5.1, D4.K (C), JP2.3, U1.8 (VOUT0) |
| 6 | VOUT1 | C4.1, D3.K (C), JP2.2, U1.7 (VOUT1) |

# Adafruit TCS3448 14-Channel Light / Color Sensor Breakout - STEMMA QT / Qwiic · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** LED1 LDR to VCC. X1 value TCS3448 uses AS7341 symbol.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, GPIO, INT, SCL, SDA, VCC · connects to X1 TCS3448 / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, C4.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, U1.2 (GND) and 2 more in the pin evidence |
| 5 | GPIO | R4.2, X1.6 (GPIO) |
| 6 | INT | R2.2, X1.7 (INT) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q2.6 (D), R3.8 (2) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q2.3 (D), R3.6 (2) |
| 1 | VCC | C2.1, CONN3.2 (V+), CONN4.2 (V+), LED1.A, R3.1, R3.3 (1), U1.3 (EN2), U1.4 (EN1), U1.5 (VIN) |

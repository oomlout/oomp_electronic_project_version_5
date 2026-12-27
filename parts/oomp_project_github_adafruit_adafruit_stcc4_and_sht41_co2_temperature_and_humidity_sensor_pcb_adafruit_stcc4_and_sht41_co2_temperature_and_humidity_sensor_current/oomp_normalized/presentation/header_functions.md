# Adafruit STCC4 and SHT41 CO2 Temperature and Humidity Sensor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · CO₂ sensor I²C

SCL and SDA reach X1 via Q2. ADDR reaches X1, SJ2 and R2. The separate SHT41 bus stays local.

[Highlight B1](blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, C4.1, Q2.2 (G), Q2.5 (G), R3.2 (1), R3.4 (1), SJ1.2, SJ2.2, U2.5 (OUT), X1.6 (VDDIO), X1.7 (VDD) and 1 more in the pin evidence |
| 6 | ADDR | R2.1, SJ2.1, X1.3 (ADDR) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, R2.2 and 3 more in the pin evidence |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q2.6 (D), R3.8 (2) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q2.3 (D), R3.6 (2) |
| 1 | VCC | C2.1, CONN3.2 (V+), CONN4.2 (V+), R3.1, R3.3 (1), U2.1 (IN), U2.3 (EN) |

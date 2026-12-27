# Adafruit Neo Key 1x4 QT I2 C · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, INT, SCL, SDA, VCC · connects to JP5 HEADER-1X670MIL / CONN3 STEMMA_I2C_QT

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, C4.1, IC2.24 (VDD), JP5.2, Q2.2 (G), Q2.5 (G), R1.1, R3.2 (1), R3.4 (1), R7.2, U2.5 (OUT) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT) and 21 more in the pin evidence |
| 6 | INT | IC2.17 (PA27/I7), JP5.6 |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), JP5.4, Q2.6 (D), R3.8 (2) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), JP5.5, Q2.3 (D), R3.6 (2) |
| 1 | VCC | C1.1, C2.1, C5.1, C6.1, C7.1, CONN3.2 (V+), CONN4.2 (V+), IC3.5 (VCC), JP5.1, LED1.1-VDD (VDD), LED2.1-VDD (VDD), LED3.1-VDD (VDD) and 5 more in the pin evidence |

## JP5 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, INT, SCL, SDA, VCC · connects to JP1 HEADER-1X670MIL / CONN3 STEMMA_I2C_QT

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, C4.1, IC2.24 (VDD), JP1.2, Q2.2 (G), Q2.5 (G), R1.1, R3.2 (1), R3.4 (1), R7.2, U2.5 (OUT) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT) and 21 more in the pin evidence |
| 6 | INT | IC2.17 (PA27/I7), JP1.6 |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), JP1.4, Q2.6 (D), R3.8 (2) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), JP1.5, Q2.3 (D), R3.6 (2) |
| 1 | VCC | C1.1, C2.1, C5.1, C6.1, C7.1, CONN3.2 (V+), CONN4.2 (V+), IC3.5 (VCC), JP1.1, LED1.1-VDD (VDD), LED2.1-VDD (VDD), LED3.1-VDD (VDD) and 5 more in the pin evidence |

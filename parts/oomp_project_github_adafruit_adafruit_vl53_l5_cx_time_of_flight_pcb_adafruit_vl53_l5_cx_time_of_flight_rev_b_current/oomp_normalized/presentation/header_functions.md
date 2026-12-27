# Adafruit VL53L5CX Time-of-Flight Distance 8x8 Pixel Camera - STEMMA QT / Qwiic · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** VL53L5CX title and VL53LC5 value conflict.

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes GND, INT, LPN, SCL, SDA, VCC · connects to CONN3 STEMMA_I2C_QT / CONN4 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C4.2, C5.2, C6.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D2.C, R4.1, U3.2 (GND) and 7 more in the pin evidence |
| 5 | INT | R4.2 (1), X1.A3 (INT) |
| 6 | LPN | D1.C |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q3.6 (D), R7.8 (2) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q3.3 (D), R7.6 (2) |
| 1 | VCC | C4.1, CONN3.2 (V+), CONN4.2 (V+), R7.1, R7.3 (1), U3.1 (IN), U3.3 (EN) |

## JP1 · Control and status

Use the control or status pins · Exposes I2C_RST

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | I2C_RST | R1.2 |

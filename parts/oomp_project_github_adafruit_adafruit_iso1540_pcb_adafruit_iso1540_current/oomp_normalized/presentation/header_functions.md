# Adafruit ISO1540 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes GND1, SCL1, SDA1, VCC1 · connects to CONN3 STEMMA_I2C_QT / X1 ISO154X

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND1 | C2.2, CONN3.1 (GND), D2.C, X1.4 (GND1) |
| 3 | SCL1 | CONN3.4 (SCL), R1.3 (1), X1.3 (SCL1) |
| 2 | SDA1 | CONN3.3 (SDA), R1.2 (1), X1.2 (SDA1) |
| 4 | VCC1 | C2.1, CONN3.2 (V+), R1.6 (2), R1.7 (2), R1.8 (2), X1.1 (VCC1) |

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes GND2, SCL2, SDA2, VCC2 · connects to CONN4 STEMMA_I2C_QT / X1 ISO154X

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND2 | C1.2, CONN4.1 (GND), D1.C, X1.5 (GND2) |
| 2 | SCL2 | CONN4.4 (SCL), R2.3 (1), X1.6 (SCL2) |
| 3 | SDA2 | CONN4.3 (SDA), R2.2 (1), X1.7 (SDA2) |
| 1 | VCC2 | C1.1, CONN4.2 (V+), R2.6 (2), R2.7 (2), R2.8 (2), X1.8 (VCC2) |

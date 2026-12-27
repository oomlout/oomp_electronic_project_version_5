# Adafruit NAU7802 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Bridge control

SCL and SDA reach IC1 along with DRDY. AVDD reaches X2 and IC1 REFP.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | AVDD | C4.2, C5.2, IC1.1 (REFP), IC1.16 (AVDD), X2.2 |
| 6 | DRDY | IC1.12 (DRDY) |
| 3 | GND | C1.2, C2.1, C3.2, C4.1, C5.1, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C and 4 more in the pin evidence |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC1.13 (SCL), R3.5 (2) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC1.14 (SDA), R3.6 (2) |
| 1 | VCC | C1.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), IC1.15 (DVDD), R3.2 (1), R3.3 (1), R3.4 (1) |

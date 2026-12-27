# Adafruit PC Joystick seesaw Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access + UPDI programming

Exposes GND, IRQ, SCL, SDA, UPDI, VIN · connects to X1 ATTINY8X6_QFN / CONN3 STEMMA_I2C_QT

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C2.2, C3.2, C4.2, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D3.C, IC1.2 (GND) and 9 more in the pin evidence |
| 5 | IRQ | D4.C, X1.15 (PC0/SCK/TB/TD.C) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R6.7 (2), X1.14 (PB0/SCL/TA.0/Y5/AIN11) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R6.6 (2), X1.13 (PB1/SDA/TA.1/Y4/AIN0) |
| 6 | UPDI | R6.4 (1), X1.19 (PA0/UPDI/~{RESET}) |
| 1 | VIN | C4.1, CONN3.2 (V+), CONN4.2 (V+), IC1.3 (~{SHDN}), IC1.5 (VIN), R6.2 (1), R6.3 (1), R6.5 (2) |

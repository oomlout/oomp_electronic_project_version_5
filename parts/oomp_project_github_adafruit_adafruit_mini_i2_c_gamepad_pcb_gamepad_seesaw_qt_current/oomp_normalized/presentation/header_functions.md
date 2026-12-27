# Gamepad Seesaw QT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access + UPDI programming

Exposes GND, IRQ, SCL, SDA, UPDI, VCC · connects to X1 ATTINY8X6_QFN / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), D3.C, JOY2.X- (A), JOY2.Y- (A), R1.1, R1.3 (1), R1.4 (1), R1.8 (2) and 10 more in the pin evidence |
| 5 | IRQ | D4.C, X1.12 (PB2/TX/TA.2) |
| 3 | SCL | CONN3.4 (SCL), R6.8 (2), X1.14 (PB0/SCL/TA.0/Y5/AIN11) |
| 4 | SDA | CONN3.3 (SDA), R6.7 (2), X1.13 (PB1/SDA/TA.1/Y4/AIN0) |
| 6 | UPDI | R1.7 (2), X1.19 (PA0/UPDI/~{RESET}) |
| 1 | VCC | C1.1, C5.1, CONN3.2 (V+), JOY2.X+ (E), JOY2.Y+ (E), R1.2 (1), R6.1, R6.2 (1), R6.5 (2), R6.6 (2), X1.4 (VDD) |

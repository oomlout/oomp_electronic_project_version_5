# Adafruit ANO Rotary Encoder to I2 C · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access + UPDI programming

Exposes GND, INT, SCL, SDA, UPDI, VCC · connects to X2 ATTINY8X6_QFN / CONN3 STEMMA_I2C_QT

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C2.2, C3.2, C4.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, R5.1, R5.2 (1) and 6 more in the pin evidence |
| 5 | INT | D2.C, X2.11 (PB3/RX/TA.0) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R1.2, X2.14 (PB0/SCL/TA.0/Y5/AIN11) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R2.2, X2.13 (PB1/SDA/TA.1/Y4/AIN0) |
| 6 | UPDI | R3.1, X2.19 (PA0/UPDI/~{RESET}) |
| 1 | VCC | C2.1, C3.1, C4.1, CONN3.2 (V+), CONN4.2 (V+), R1.1, R2.1, R3.2, R4.1, R7.1, X2.4 (VDD) |

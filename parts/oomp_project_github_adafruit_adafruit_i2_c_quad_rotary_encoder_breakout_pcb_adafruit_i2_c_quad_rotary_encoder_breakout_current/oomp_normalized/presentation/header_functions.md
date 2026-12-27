# Adafruit I2 C Quad Rotary Encoder Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access + UPDI programming

Exposes GND, INT, SCL, SDA, UPDI, VCC · connects to IC1 ATTINY8X7-MU / JP5 HEADER-1X670MIL

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT) and 29 more in the pin evidence |
| 5 | INT | IC1.8 (PA07/Y3/AIN7), JP5.5, R5.2 |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC1.16 (PB0/SCL/TA.0/Y5/AIN11), JP5.3, R3.2 |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC1.15 (PB1/SDA/TA.1/Y4/AIN0), JP5.4, R4.2 |
| 6 | UPDI | IC1.23 (PA0/UPDI/~{RESET}), JP5.6, R7.1 |
| 1 | VCC | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, CONN3.2 (V+), CONN4.2 (V+), D1.A, IC1.4 (VDD), JP5.1 and 8 more in the pin evidence |

## JP5 · I²C access + UPDI programming

Exposes GND, INT, SCL, SDA, UPDI, VCC · connects to IC1 ATTINY8X7-MU / JP1 HEADER-1X670MIL

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT) and 29 more in the pin evidence |
| 5 | INT | IC1.8 (PA07/Y3/AIN7), JP1.5, R5.2 |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC1.16 (PB0/SCL/TA.0/Y5/AIN11), JP1.3, R3.2 |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC1.15 (PB1/SDA/TA.1/Y4/AIN0), JP1.4, R4.2 |
| 6 | UPDI | IC1.23 (PA0/UPDI/~{RESET}), JP1.6, R7.1 |
| 1 | VCC | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, CONN3.2 (V+), CONN4.2 (V+), D1.A, IC1.4 (VDD), JP1.1 and 8 more in the pin evidence |

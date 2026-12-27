# Adafruit Neo Driver STEMMA QT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access + UPDI programming

Exposes GND, NEOPIX_OUT, SCL, SDA, UPDI, VIN · connects to X1 ATTINY1616_QFN / CONN3 STEMMA_I2C_QT

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | A0.2, A1.2, A2.2, C2.2, C4.2, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT) and 8 more in the pin evidence |
| 5 | NEOPIX_OUT | JP3.2, R2.1, X2.2 |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R6.7 (2), X1.14 (PB0/SCL/TA.0/Y5/AIN11) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R6.6 (2), X1.13 (PB1/SDA/TA.1/Y4/AIN0) |
| 6 | UPDI | R6.4 (1), X1.19 (PA0/UPDI/~{RESET}) |
| 1 | VIN | C4.1, CONN3.2 (V+), CONN4.2 (V+), IC1.3 (~{SHDN}), IC1.5 (VIN), R6.2 (1), R6.3 (1), R6.5 (2) |

## JP2 · Power rails

Exposes GND, V+

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | A0.2, A1.2, A2.2, C2.2, C4.2, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT) and 8 more in the pin evidence |
| 2 | V+ | JP3.1, X2.3, X3.1 |

## JP3 · LED data and power

Connect a pixel string to NEOPIX_OUT, V+ and ground.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | A0.2, A1.2, A2.2, C2.2, C4.2, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT) and 8 more in the pin evidence |
| 2 | NEOPIX_OUT | JP1.5, R2.1, X2.2 |
| 1 | V+ | JP2.2, X2.3, X3.1 |

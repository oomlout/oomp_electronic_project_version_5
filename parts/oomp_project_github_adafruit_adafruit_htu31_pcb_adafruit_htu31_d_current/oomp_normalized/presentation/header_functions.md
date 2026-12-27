# Adafruit HTU31 D · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · HTU31D control

SCL and SDA go to X1. Pins 5 and 6 reach RESET and ADDR.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | ADDR | R5.5 (2), SJ1.1, X1.3 (ADR) |
| 2 | GND | C5.2, C6.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, R5.4 (1), X1.2 (GND) |
| 5 | RESET | R2.1, X1.4 (RST) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R5.7 (2), X1.6 (SCL) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R5.6 (2), X1.1 (SDA) |
| 1 | VCC | CONN3.2 (V+), CONN4.2 (V+), R1.1, R2.2, R5.2 (1), R5.3 (1), R5.8 (2), SJ1.2 |

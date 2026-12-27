# Adafruit HDC3021 Precision Temperature Humidity Sensor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Humidity bus and alerts

SCL and SDA reach X1 and both QT ports. Pins 5 and 6 expose reset and ALERT directly.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | ALERT | X1.3 (ALERT) |
| 2 | GND | C1.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, R3.5 (2), R3.6 (2), X1.8 (GND) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R3.8 (2), X1.4 (SCL) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R3.7 (2), X1.1 (SDA) |
| 1 | VCC | C1.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), R3.1, R3.2 (1), SJ1.2, SJ2.2, SJ3.2, X1.5 (VDD) |
| 5 | ~{RESET} | X1.6 (~{RESET}) |

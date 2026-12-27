# Adafruit MCP4725 QT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · DAC and output

SCL and SDA reach U1. Pin 5 sets A0 and pin 6 takes VOUT.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | A0 | R1.8 (2), SJ1.2, U1.6 (A0) |
| 2 | GND | C3.2, C4.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, R1.1, U1.2 (GND), X1.1 |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R1.3 (1), U1.5 (SCL) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R1.2 (1), U1.4 (SDA) |
| 1 | VCC | C3.1, C4.1, CONN3.2 (V+), CONN4.2 (V+), R1.4 (1), R1.6 (2), R1.7 (2), SJ1.1, U1.3 (VDD) |
| 6 | VOUT | U1.1 (VOUT), X1.2 |

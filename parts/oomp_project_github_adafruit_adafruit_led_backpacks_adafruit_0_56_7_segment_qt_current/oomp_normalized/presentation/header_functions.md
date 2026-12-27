# Adafruit 0.56 7 Segment QT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## CN1 · I²C display

SCL and SDA reach the HT16K33 with 10k pulls to VDD. Pins 3 and 4 carry GND and VDD.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), D2.C, U2.P$1 (VSS) |
| 1 | SCL | CONN1.4 (SCL), CONN2.4 (SCL), R1.2, U2.P$26 (SCL) |
| 2 | SDA | CONN1.3 (SDA), CONN2.3 (SDA), R2.2, U2.P$27 (SDA) |
| 4 | VDD | C1.1, CONN1.2 (V+), CONN2.2 (V+), LEDJMP0.1, R1.1, R2.1, U2.P$28 (VDD) |

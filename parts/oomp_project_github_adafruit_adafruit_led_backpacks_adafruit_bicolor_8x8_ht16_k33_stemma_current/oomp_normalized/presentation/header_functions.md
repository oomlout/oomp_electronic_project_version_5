# Adafruit Bicolor 8x8 HT16 K33 STEMMA · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## CN1 · Matrix I²C

SCL and SDA reach U2 pads 26 and 27. VDD and GND supply the driver. Both QT ports share the pair.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, C3.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), U2.P$1 (VSS) |
| 1 | SCL | CONN1.4 (SCL), CONN2.4 (SCL), R1.2, U2.P$26 (SCL) |
| 2 | SDA | CONN1.3 (SDA), CONN2.3 (SDA), R2.2, U2.P$27 (SDA) |
| 4 | VDD | C1.1, C2.1, C3.1, CONN1.2 (V+), CONN2.2 (V+), R1.1, R2.1, U2.P$28 (VDD) |

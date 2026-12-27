# PCA9546 STEMMA QT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Upstream bus

SCL and SDA cross Q2 to U3. RESET reaches U3 directly.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, C4.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT) and 13 more in the pin evidence |
| 5 | RESET | R1.7 (2), U3.3 (#RESET) |
| 3 | SCL | CONN4.4 (SCL), Q2.6 (D), R7.5 (2) |
| 4 | SDA | CONN4.3 (SDA), Q2.3 (D), R7.7 (2) |
| 1 | VCC | C2.1, CONN4.2 (V+), R7.2 (1), R7.4 (1), SJ1.1, U2.1 (IN), U2.3 (EN) |

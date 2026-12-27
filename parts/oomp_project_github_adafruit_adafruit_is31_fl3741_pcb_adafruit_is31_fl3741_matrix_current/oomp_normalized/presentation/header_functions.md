# Adafruit IS31 FL3741 Matrix · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP5 · Matrix bus

SCL and SDA join X1 and both QT sockets. INT, SHUTDOWN and ADDR share the row.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | ADDR | SJ1.1, SJ2.1, SJ3.1, SJ4.1, X1.8 (ADDR) |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, CONN1.1 (GND), CONN1.MT1 (MT), CONN1.MT2 (MT), CONN2.1 (GND), CONN2.MT1 (MT), CONN2.MT2 (MT) and 6 more in the pin evidence |
| 7 | INT | R7.3 (1), X1.7 (INTB) |
| 3 | SCL | CONN1.4 (SCL), CONN2.4 (SCL), R7.8 (2), SJ2.2, X1.10 (SCL) |
| 4 | SDA | CONN1.3 (SDA), CONN2.3 (SDA), R7.7 (2), SJ3.2, X1.9 (SDA) |
| 5 | SHUTDOWN | R7.4 (1), X1.11 (SDB) |
| 1 | VCC | C1.1, C2.1, C3.1, C4.1, C5.1, C6.1, CONN1.2 (V+), CONN2.2 (V+), R7.1, R7.2 (1), R7.5 (2), R7.6 (2) and 4 more in the pin evidence |

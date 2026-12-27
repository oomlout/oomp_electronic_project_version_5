# Adafruit DS2482 S 800 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes A0, A1, GND, SCL, SDA, VCC · connects to X1 DS2482-800 / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | A0 | R4.2, SJ2.1, X1.8 (ADDR0) |
| 6 | A1 | R1.2, SJ4.2, X1.7 (ADDR1) |
| 2 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, JP2.12, JP2.15 and 10 more in the pin evidence |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R3.6 (2), X1.2 (SCL) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R3.7 (2), X1.3 (SDA) |
| 1 | VCC | C1.1, C2.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), JP2.1, JP2.10, JP2.13, JP2.16, JP2.19, JP2.22, JP2.4 and 8 more in the pin evidence |

## JP2 · 1-Wire data

Access the 1-Wire data line · Exposes GND, OW0, OW1, OW2, OW3, OW4, OW5 and more · connects to X1 DS2482-800

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 12 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, JP1.2, R1.1 and 3 more in the pin evidence |
| 15 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, JP1.2, R1.1 and 3 more in the pin evidence |
| 18 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, JP1.2, R1.1 and 3 more in the pin evidence |
| 21 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, JP1.2, R1.1 and 3 more in the pin evidence |
| 24 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, JP1.2, R1.1 and 3 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, JP1.2, R1.1 and 3 more in the pin evidence |
| 6 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, JP1.2, R1.1 and 3 more in the pin evidence |
| 9 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, JP1.2, R1.1 and 3 more in the pin evidence |
| 2 | OW0 | X1.14 (OW0) |
| 5 | OW1 | X1.15 (OW1) |
| 8 | OW2 | X1.16 (OW2) |
| 11 | OW3 | X1.1 (OW3) |
| 14 | OW4 | X1.12 (OW4) |
| 17 | OW5 | X1.11 (OW5) |
| 20 | OW6 | X1.10 (OW6) |
| 23 | OW7 | X1.9 (OW7) |
| 1 | VCC | C1.1, C2.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), JP1.1, R3.2 (1), R3.3 (1), SJ1.2, SJ2.2, SJ3.1, SJ4.1 and 1 more in the pin evidence |
| 10 | VCC | C1.1, C2.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), JP1.1, R3.2 (1), R3.3 (1), SJ1.2, SJ2.2, SJ3.1, SJ4.1 and 1 more in the pin evidence |
| 13 | VCC | C1.1, C2.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), JP1.1, R3.2 (1), R3.3 (1), SJ1.2, SJ2.2, SJ3.1, SJ4.1 and 1 more in the pin evidence |
| 16 | VCC | C1.1, C2.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), JP1.1, R3.2 (1), R3.3 (1), SJ1.2, SJ2.2, SJ3.1, SJ4.1 and 1 more in the pin evidence |
| 19 | VCC | C1.1, C2.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), JP1.1, R3.2 (1), R3.3 (1), SJ1.2, SJ2.2, SJ3.1, SJ4.1 and 1 more in the pin evidence |
| 22 | VCC | C1.1, C2.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), JP1.1, R3.2 (1), R3.3 (1), SJ1.2, SJ2.2, SJ3.1, SJ4.1 and 1 more in the pin evidence |
| 4 | VCC | C1.1, C2.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), JP1.1, R3.2 (1), R3.3 (1), SJ1.2, SJ2.2, SJ3.1, SJ4.1 and 1 more in the pin evidence |
| 7 | VCC | C1.1, C2.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), JP1.1, R3.2 (1), R3.3 (1), SJ1.2, SJ2.2, SJ3.1, SJ4.1 and 1 more in the pin evidence |

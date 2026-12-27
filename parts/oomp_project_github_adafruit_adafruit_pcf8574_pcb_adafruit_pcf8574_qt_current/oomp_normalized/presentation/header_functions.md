# Adafruit PCF8574 QT · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes A0, GND, INT, SCL, SDA, VCC · connects to IC1 PCF8574RGY / CONN3 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | A0 | IC1.6 (A0), R1.7 (2), SJ1.1 |
| 2 | GND | C1.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, IC1.15 (VSS), IC1.21 (VSS), JP3.1 and 3 more in the pin evidence |
| 5 | INT | IC1.1 (~{INT}), R1.1 |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), IC1.2 (SCL), R3.4 (1) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), IC1.4 (SDA), R3.3 (1) |
| 1 | VCC | C1.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), IC1.5 (VDD), JP3.10, R1.8 (2), R3.2 (1), R3.5 (2), R3.6 (2), SJ1.2, SJ2.2 and 1 more in the pin evidence |

## JP3 · Digital I/O

Connect external digital inputs or outputs · Exposes GND, P0, P1, P2, P3, P4, P5 and more · connects to IC1 PCF8574RGY

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, IC1.15 (VSS), IC1.21 (VSS), JP1.2 and 3 more in the pin evidence |
| 2 | P0 | IC1.10 (P0) |
| 3 | P1 | IC1.11 (P1) |
| 4 | P2 | IC1.12 (P2) |
| 5 | P3 | IC1.14 (P3) |
| 6 | P4 | IC1.16 (P4) |
| 7 | P5 | IC1.17 (P5) |
| 8 | P6 | IC1.19 (P6) |
| 9 | P7 | IC1.20 (P7) |
| 10 | VCC | C1.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), IC1.5 (VDD), JP1.1, R1.8 (2), R3.2 (1), R3.5 (2), R3.6 (2), SJ1.2, SJ2.2 and 1 more in the pin evidence |

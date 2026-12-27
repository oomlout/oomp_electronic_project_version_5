# Adafruit PMSA003 I · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** JP2 exposes the translated bus on pins 8 and 10. Sensor absent from schematic as standalone IC. IC1 5.0V and flying capacitor.

## JP3 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, RESET, SCL, SDA, SET, VCC · connects to CONN3 STEMMA_I2C_QT / CONN4 STEMMA_I2C_QT

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, Q2.2 (G), Q2.5 (G), R1.1, R2.1, R3.2 (1), R3.4 (1), R4.1, U2.5 (OUT) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C and 4 more in the pin evidence |
| 6 | RESET | D3.C |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q2.6 (D), R3.8 (2) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q2.3 (D), R3.6 (2) |
| 7 | SET | D2.C |
| 1 | VCC | C2.1, C5.1, CONN3.2 (V+), CONN4.2 (V+), IC1.5 (VIN), R3.1, R3.3 (1), U2.1 (IN), U2.3 (EN) |

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes 5.0V, GND, RESET_3V, SCL_3V, SDA_3V, SET_3V · connects to Q2 BSS138 / R4 100K

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5.0V | C4.1, IC1.1 (5VO) |
| 2 | 5.0V | C4.1, IC1.1 (5VO) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C and 3 more in the pin evidence |
| 4 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C and 3 more in the pin evidence |
| 6 | RESET_3V | D3.A, R4.2 |
| 8 | SCL_3V | Q2.1 (S), R3.7 (2) |
| 10 | SDA_3V | Q2.4 (S), R3.5 (2) |
| 9 | SET_3V | D2.A, IC1.3 (~{SHDN}), R2.2 |
| 5 | unconnected-(JP2-Pad5) | — |
| 7 | unconnected-(JP2-Pad7) | — |

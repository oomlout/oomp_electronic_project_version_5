# Adafruit AMG8833 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Thermal array

SCL and SDA reach the translated sensor bus. INT goes directly to pin 6.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C6.1, C8.1, Q3.2 (G), Q3.5 (G), R1.2, R5.2, R8.2 (1), R8.4 (1), R9.1, U1.13 (VPP), U1.9 (VDD) and 1 more in the pin evidence |
| 3 | GND | C1.2, C3.2, C6.2, C7.2, C8.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C and 4 more in the pin evidence |
| 6 | INT | R1.1, U1.4 (INT) |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q3.6 (D), R8.8 (2) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q3.3 (D), R8.6 (2) |
| 1 | VCC | C7.1, CONN3.2 (V+), CONN4.2 (V+), R8.1, R8.3 (1), U3.1 (IN), U3.3 (EN) |

## JP2 · Isolated lands

No external signal group on these contacts. Check any added wiring separately.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | unconnected-(JP2-Pad1) | — |
| 2 | unconnected-(JP2-Pad2) | — |
| 3 | unconnected-(JP2-Pad3) | — |
| 4 | unconnected-(JP2-Pad4) | — |
| 5 | unconnected-(JP2-Pad5) | — |
| 6 | unconnected-(JP2-Pad6) | — |

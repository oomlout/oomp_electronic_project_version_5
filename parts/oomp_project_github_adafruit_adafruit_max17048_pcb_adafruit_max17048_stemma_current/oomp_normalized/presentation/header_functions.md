# Adafruit MAX17048 STEMMA · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Verify the MAX17048 device mapping. X3 SDA and SCL labels oppose the connector functions in both original files.

## JP1 · I²C and fuel gauge control

INT and QSTART accompany the bus. Verify the pin mapping. SCL on pin 3 reaches X3 SDA and SDA on pin 4 reaches X3 SCL.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, CONN3.1 (GND), CONN4.1 (GND), JP2.2, R2.2, R3.4 (1), X1.1, X1.NC1 (P$1), X1.NC2 (P$1), X2.1, X2.NC1 (P$1) and 4 more in the pin evidence |
| 5 | INT | R3.3 (1), X3.5 (~{ALRT}) |
| 6 | QSTART | R2.1, X3.6 (QSTRT) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R3.8 (2), X3.7 (SDA) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R3.7 (2), X3.8 (SCL) |
| 1 | VCC | C2.1, CONN3.2 (V+), CONN4.2 (V+), R3.1, R3.2 (1), R3.6 (2), SJ1.2, SJ2.1 |

## JP2 · Battery access

Access the battery connections · Exposes GND, VBAT

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, CONN3.1 (GND), CONN4.1 (GND), JP1.2, R2.2, R3.4 (1), X1.1, X1.NC1 (P$1), X1.NC2 (P$1), X2.1, X2.NC1 (P$1) and 4 more in the pin evidence |
| 1 | VBAT | C1.1, SJ2.3, X1.2, X2.2, X3.2 (CELL) |

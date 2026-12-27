# Adafruit TSC2007 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C and control

Q2 translates SCL/SDA. INT reaches IC1 and SJ4.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C3.1, IC1.1 (VDD), Q2.2 (G), Q2.5 (G), R1.1, R1.2 (1), R3.2 (1), R3.4 (1), SJ1.1, SJ2.1, U2.5 (OUT) |
| 3 | GND | C1.2, C2.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, IC1.6 (GND), R1.3 (1) and 2 more in the pin evidence |
| 6 | INT | IC1.10 (~{PENIRQ}), SJ4.1 |
| 4 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q2.6 (D), R3.8 (2) |
| 5 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q2.3 (D), R3.6 (2) |
| 1 | VCC | C2.1, CONN3.2 (V+), CONN4.2 (V+), R3.1, R3.3 (1), U2.1 (IN), U2.3 (EN) |

## JP4 · Panel contacts

JP4 carries X+ and Y+. JP5 carries X− and Y− to IC1.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | X+ | IC1.2 (X+), U$4.1 (4) |
| 2 | Y+ | IC1.3 (Y+), U$4.2 (3) |

## JP5 · Panel contacts

JP4 carries X+ and Y+. JP5 carries X− and Y− to IC1.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | X- | IC1.4 (X-), U$4.3 (2) |
| 1 | Y- | IC1.5 (Y-), U$4.4 (1) |

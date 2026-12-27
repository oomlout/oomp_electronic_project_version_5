# Adafruit Trellis 4x4 3mm HT16 K33 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, INT, SCL, SDA, VCC · connects to U1 HT16K33 28SOP / R1 10K

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.1, C2.1, C3.1, C4.1, C5.1, JP2.3, JP3.3, JP4.3, U1.P$1 (VSS) |
| 1 | INT | D13.A, JP2.1, JP3.1, JP4.1 |
| 4 | SCL | JP2.4, JP3.4, JP4.4, R1.1, U1.P$26 (SCL) |
| 5 | SDA | JP2.5, JP3.5, JP4.5, R2.2, U1.P$27 (SDA) |
| 2 | VCC | C1.2, C2.2, C3.2, C4.2, C5.2, JP2.2, JP3.2, JP4.2, R1.2, R2.1, U1.P$28 (VDD) |

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes GND, INT, SCL, SDA, VCC · connects to U1 HT16K33 28SOP / R1 10K

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.1, C2.1, C3.1, C4.1, C5.1, JP1.3, JP3.3, JP4.3, U1.P$1 (VSS) |
| 1 | INT | D13.A, JP1.1, JP3.1, JP4.1 |
| 4 | SCL | JP1.4, JP3.4, JP4.4, R1.1, U1.P$26 (SCL) |
| 5 | SDA | JP1.5, JP3.5, JP4.5, R2.2, U1.P$27 (SDA) |
| 2 | VCC | C1.2, C2.2, C3.2, C4.2, C5.2, JP1.2, JP3.2, JP4.2, R1.2, R2.1, U1.P$28 (VDD) |

## JP3 · I²C access

Connect a controller to the clock and data pair · Exposes GND, INT, SCL, SDA, VCC · connects to U1 HT16K33 28SOP / R1 10K

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.1, C2.1, C3.1, C4.1, C5.1, JP1.3, JP2.3, JP4.3, U1.P$1 (VSS) |
| 1 | INT | D13.A, JP1.1, JP2.1, JP4.1 |
| 4 | SCL | JP1.4, JP2.4, JP4.4, R1.1, U1.P$26 (SCL) |
| 5 | SDA | JP1.5, JP2.5, JP4.5, R2.2, U1.P$27 (SDA) |
| 2 | VCC | C1.2, C2.2, C3.2, C4.2, C5.2, JP1.2, JP2.2, JP4.2, R1.2, R2.1, U1.P$28 (VDD) |

## JP4 · I²C access

Connect a controller to the clock and data pair · Exposes GND, INT, SCL, SDA, VCC · connects to U1 HT16K33 28SOP / R1 10K

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.1, C2.1, C3.1, C4.1, C5.1, JP1.3, JP2.3, JP3.3, U1.P$1 (VSS) |
| 1 | INT | D13.A, JP1.1, JP2.1, JP3.1 |
| 4 | SCL | JP1.4, JP2.4, JP3.4, R1.1, U1.P$26 (SCL) |
| 5 | SDA | JP1.5, JP2.5, JP3.5, R2.2, U1.P$27 (SDA) |
| 2 | VCC | C1.2, C2.2, C3.2, C4.2, C5.2, JP1.2, JP2.2, JP3.2, R1.2, R2.1, U1.P$28 (VDD) |

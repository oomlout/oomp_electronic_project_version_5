# PIR Movement Sensor · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K1 · PIR direct and timed outputs

REL taps the AM312 and Q1 gate. OUT taps the NE555 delay circuit. Pins 1 and 4 carry GND and 5V.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5V | C3.1, JP1.2, JP2.1, R1.2, R1.3, R2.2, U3.4 (RESET), U3.8 (Vcc) |
| 1 | GND | C1.1, C2.1, C3.2, C4.2, C5.2 (-), Q1.2 (S), Q2.2 (E), U1.3 (VSS), U2.2 (GND), U3.1 (GND) |
| 3 | OUT | U3.3 (OUT) |
| 2 | REL | Q1.1 (G), U1.2 (REL) |

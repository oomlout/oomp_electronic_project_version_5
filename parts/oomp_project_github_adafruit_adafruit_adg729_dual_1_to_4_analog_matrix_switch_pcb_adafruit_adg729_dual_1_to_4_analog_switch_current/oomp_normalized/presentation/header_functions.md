# Adafruit ADG729 Dual 1 to 4 Analog Switch · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Matrix control

SCL and SDA reach X2. A0, A1, DA and DB are also exposed.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | A0 | R3.2 (1), SJ2.1, X2.16 (A0) |
| 6 | A1 | R3.1, SJ3.1, X2.2 (A1) |
| 8 | DA | X2.8 (DA) |
| 7 | DB | X2.9 (DB) |
| 2 | GND | C1.2, C3.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, R3.7 (2), R3.8 (2), X2.15 (GND) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R3.6 (2), X2.1 (SCL) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R3.5 (2), X2.3 (SDA) |
| 1 | VCC | C1.1, C3.1, CONN3.2 (V+), CONN4.2 (V+), R3.3 (1), R3.4 (1), SJ1.2, SJ2.2, SJ3.2, X2.14 (VDD) |

## JP2 · ADG729 channels

S1A to S4A and S1B to S4B reach the switch directly. Routing depends on its programmed state.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | S1A | X2.4 (S1A) |
| 5 | S1B | X2.13 (S1B) |
| 2 | S2A | X2.5 (S2A) |
| 6 | S2B | X2.12 (S2B) |
| 3 | S3A | X2.6 (S3A) |
| 7 | S3B | X2.11 (S3B) |
| 4 | S4A | X2.7 (S4A) |
| 8 | S4B | X2.10 (S4B) |

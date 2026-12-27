# Adafruit PCT2075 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Temperature bus

SCL and SDA reach U$2. Pin 5 takes its OS signal.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, CONN3.1 (GND), CONN4.1 (GND), D1.C, SJ4.1, SJ5.1, SJ6.1, U$2.4 (GND) |
| 5 | INT | R3.5 (2), U$2.3 (OS) |
| 3 | SCL | CONN3.4 (SCL), CONN4.4 (SCL), R3.6 (2), U$2.2 (SCL) |
| 4 | SDA | CONN3.3 (SDA), CONN4.3 (SDA), R3.7 (2), U$2.1 (SDA) |
| 1 | VCC | C1.1, C2.1, CONN3.2 (V+), CONN4.2 (V+), R3.2 (1), R3.3 (1), R3.4 (1), R3.8 (2), SJ4.3, SJ5.3, SJ6.3, U$2.8 (VCC) |

## JP2 · Address lines

A0, A1 and A2 are address inputs with SJ4 to SJ6 rail choices.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | A0 | SJ4.2, U$2.7 (A0) |
| 2 | A1 | SJ5.2, U$2.6 (A1) |
| 3 | A2 | SJ6.2, U$2.5 (A2) |

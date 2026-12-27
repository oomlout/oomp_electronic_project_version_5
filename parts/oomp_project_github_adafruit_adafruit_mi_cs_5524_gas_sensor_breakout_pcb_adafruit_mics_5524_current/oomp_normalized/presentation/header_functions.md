# Adafruit MICS 5524 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Gas signal and enable

Pins 1–4 carry 5.0V, GND, AOUT from U1.D and ENABLE at Q1 gate.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5.0V | Q1.2 (S) |
| 3 | AOUT | R2.2, U1.D |
| 4 | ENABLE | Q1.1 (G), R3.1 |
| 2 | GND | R1.1, R2.1, R3.2 |

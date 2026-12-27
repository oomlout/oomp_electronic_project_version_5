# Spark Fun Opto Isolator Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Isolated outputs

OUT1 and OUT2 reach the collectors of Q2 and Q1 with VCC and HV-GND on the output side.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HV-GND | Q1.2 (E), Q2.2 (E), U1.5 (ET2), U1.7 (ET1) |
| 4 | OUT1 | Q2.3 (C), R6.1 |
| 2 | OUT2 | Q1.3 (C), R5.1 |
| 3 | VCC | R3.2, R4.2, R5.2, R6.2 |

## JP2 · Optocoupler inputs

IN1 and IN2 expose the input side and its GND return. HV-GND is separate.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | U1.2 (C1), U1.4 (C2) |
| 2 | IN1 | R1.1 |
| 3 | IN2 | R2.1 |
| 1 | unconnected-(JP2-Pad1) | — |

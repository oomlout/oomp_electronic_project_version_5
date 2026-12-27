# sound detector · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Audio, envelope and gate

Pins 5, 4 and 3 receive AUDIO, ENVELOPE and GATE via R19, R18 and R15. SJ1 controls the LED branch.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | AUDIO | R19.2 |
| 4 | ENVELOPE | R18.2 |
| 3 | GATE | R15.2 |
| 1 | GND | C1.2, C3.2, IC1.11 (-V), IC1.5 (+IN), MIC1.2, R6.1, R9.1, R12.1, R16.1 |
| 2 | VCC | C3.1, IC1.4 (+V), R1.2, R5.2, R11.2 |

# Adafruit TSMP96000 Code Learning IR Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** O1 TSMP96000 versus TSMP9600TT receiver

## JP1 · IR receiver output

Read SIGNAL alongside VIN and ground. JP2 carries the same three nets.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, D2.C, JP2.3, O1.1 (GND), X4.1 |
| 1 | SIGNAL | JP2.1, O1.4 (OUT), SJ2.2, X4.3 |
| 2 | VIN | C1.1, JP2.2, O1.3 (VS), R1.1, SJ1.2, X4.2 |

## JP2 · IR receiver output

Read SIGNAL alongside VIN and ground. JP1 carries the same three nets.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, D2.C, JP1.3, O1.1 (GND), X4.1 |
| 1 | SIGNAL | JP1.1, O1.4 (OUT), SJ2.2, X4.3 |
| 2 | VIN | C1.1, JP1.2, O1.3 (VS), R1.1, SJ1.2, X4.2 |

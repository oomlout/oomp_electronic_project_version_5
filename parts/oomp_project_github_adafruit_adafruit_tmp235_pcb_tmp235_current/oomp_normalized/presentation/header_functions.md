# TMP235 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Temperature output

Pin 1 carries SIGNAL from TMP235 VOUT, also on X4 pin 3. Pins 2 and 3 are VIN and GND.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, D2.C, X1.2 (GND), X4.1 |
| 1 | SIGNAL | X1.3 (VOUT), X4.3 |
| 2 | VIN | C1.1, SJ1.2, X1.4 (VDD), X4.2 |

# Adafruit LM4040 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Voltage references

2.048V and 4.096V are the reference nets on D1 and D2. VIN and GND supply the circuit.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 2.048V | D1.1 (+), R1.1, R3.1 |
| 4 | 4.096V | D2.1 (+), R2.1, R4.1 |
| 2 | GND | D1.2 (-), D2.2 (-), R3.2, R4.2 |
| 1 | VIN | R1.2, R2.2 |

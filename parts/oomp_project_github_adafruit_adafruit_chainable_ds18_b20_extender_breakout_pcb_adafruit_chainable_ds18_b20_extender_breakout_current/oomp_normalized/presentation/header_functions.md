# Adafruit Chainable DS18 B20 Extender Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** U1 HC versus LVC inverter

## JP1 · Signal access

Exposes GND, SIGNAL, VIN · connects to JP3 3p 2.54mm Term / U1 74HC1G04 SC-70

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, D1.C, D2.C, JP2.3, JP3.3, U1.3 (GND), X1.1, X4.1 |
| 1 | SIGNAL | JP2.1, JP3.2, R2.1, U1.2 (A), X1.3, X4.3 |
| 2 | VIN | C1.1, C2.1, JP2.2, JP3.1, SJ1.2, SJ3.2, U1.5 (VCC), X1.2, X4.2 |

## JP2 · Signal access

Exposes GND, SIGNAL, VIN · connects to JP3 3p 2.54mm Term / U1 74HC1G04 SC-70

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, D1.C, D2.C, JP1.3, JP3.3, U1.3 (GND), X1.1, X4.1 |
| 1 | SIGNAL | JP1.1, JP3.2, R2.1, U1.2 (A), X1.3, X4.3 |
| 2 | VIN | C1.1, C2.1, JP1.2, JP3.1, SJ1.2, SJ3.2, U1.5 (VCC), X1.2, X4.2 |

# Adafruit STEMMA Analog SPDT Switch · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Signal access

Exposes GND, SIGNAL, VIN

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, D1.C, D2.C, JP4.1, X1.3 (GND), X4.1 |
| 1 | SIGNAL | JP4.3, SJ2.2, X1.1 (SIG), X4.3 |
| 2 | VIN | D3.A, JP4.2, SJ1.2, X4.2 |

## JP4 · Switch contacts

Exposes COM, GND, NC, NO, SIGNAL, VIN · connects to JP3 3p 2.54mm Term

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | COM | JP3.2, X1.5 (COM) |
| 1 | GND | C1.2, C2.2, D1.C, D2.C, JP1.3, X1.3 (GND), X4.1 |
| 6 | NC | JP3.1, X1.4 (NC) |
| 4 | NO | JP3.3, X1.6 (NO) |
| 3 | SIGNAL | JP1.1, SJ2.2, X1.1 (SIG), X4.3 |
| 2 | VIN | D3.A, JP1.2, SJ1.2, X4.2 |

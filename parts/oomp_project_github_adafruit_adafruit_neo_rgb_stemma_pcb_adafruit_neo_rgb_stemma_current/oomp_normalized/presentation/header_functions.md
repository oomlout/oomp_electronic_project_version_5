# Adafruit Neo RGB Stemma · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Pixel control

SIGNAL goes to IC3. VIN and GND are shared with X4.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, D1.C, D2.C, IC1.4 (GND), IC2.4 (GND), IC3.2 (GND), JP4.1, Q1.2 (S), Q2.2 (S), Q3.2 (S), U1.2 (GND) and 1 more in the pin evidence |
| 1 | SIGNAL | IC3.1 (1A), JP2.1, SJ2.2, X4.3 |
| 2 | VIN | C1.1, JP4.2, SJ1.2, U1.1 (IN), U1.3 (EN), X4.2 |

## JP2 · Input tap

SIGNAL reaches IC3 before the buffer.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | SIGNAL | IC3.1 (1A), JP1.1, SJ2.2, X4.3 |

## JP3 · Data output

DOUT comes directly from IC1 DO.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | DOUT | IC1.5 (DO) |

# Adafruit TSSP77038 IR Demodulator Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · IR receiver output

SIGNAL comes from X1 OUT on pin 2 and can reach D1 via SJ2. VIN and GND are shared with X4.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, D2.C, JP2.3, X1.1 (GND), X1.4 (GND), X4.1 |
| 1 | SIGNAL | JP2.1, SJ2.2, X1.2 (OUT), X4.3 |
| 2 | VIN | C1.1, JP2.2, R1.1, SJ1.2, X1.3 (VCC), X4.2 |

## JP2 · IR receiver output

SIGNAL comes from X1 OUT on pin 2 and can reach D1 via SJ2. VIN and GND are shared with X4.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, D2.C, JP1.3, X1.1 (GND), X1.4 (GND), X4.1 |
| 1 | SIGNAL | JP1.1, SJ2.2, X1.2 (OUT), X4.3 |
| 2 | VIN | C1.1, JP1.2, R1.1, SJ1.2, X1.3 (VCC), X4.2 |

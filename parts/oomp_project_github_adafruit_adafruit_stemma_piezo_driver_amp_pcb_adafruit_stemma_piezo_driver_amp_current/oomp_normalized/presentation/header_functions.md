# Adafruit STEMMA Piezo Driver Amp · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Piezo control

SIGNAL feeds X1. VIN and GND also reach X4.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C4.2, C7.2, D1.C, D2.C, JP2.1, R1.2, R2.2, X1.5 (GND), X1.MT (GND), X4.1 |
| 1 | SIGNAL | JP2.3, SJ2.2, X1.3 (DIN), X4.3 |
| 2 | VIN | C7.1, JP2.2, SJ1.2, SW1.1OFF, SW1.2OFF, X1.12 (VIN), X4.2 |

## JP2 · Piezo outputs

VO+ and VO- share X2. SIGNAL goes to X1 alongside VIN and GND.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C4.2, C7.2, D1.C, D2.C, JP1.3, R1.2, R2.2, X1.5 (GND), X1.MT (GND), X4.1 |
| 3 | SIGNAL | JP1.1, SJ2.2, X1.3 (DIN), X4.3 |
| 2 | VIN | C7.1, JP1.2, SJ1.2, SW1.1OFF, SW1.2OFF, X1.12 (VIN), X4.2 |
| 4 | VO+ | X1.7 (VO1), X2.1 |
| 5 | VO- | X1.6 (VO2), X2.2 |

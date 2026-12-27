# Slider Potentiometer · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## K1 · Slider channel A

OUTA carries the first slider signal alongside VCCA and GND.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.1, K2.1, R1.1a, R1.1b |
| 3 | OUTA | C1.1, R1.2a |
| 2 | VCCA | R1.3a |

## K2 · Slider channel B

OUTB carries the second slider signal alongside VCCB and GND.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.1, K1.1, R1.1a, R1.1b |
| 3 | OUTB | C2.2, R1.2b |
| 2 | VCCB | R1.3b |

# Rotary Switch Potentiometer · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Resistor ladder tap

Pin 2 reaches the rotary common. Pins 1 and 3 reach the ends at R1 and R9.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | Net-(JP1-Pad2) | SW1.COMMON |
| 1 | Net-(R1-1) | R1.P$1 (1), SW1.1 |
| 3 | Net-(R9-2) | R9.P$2 (2), SW1.10 |

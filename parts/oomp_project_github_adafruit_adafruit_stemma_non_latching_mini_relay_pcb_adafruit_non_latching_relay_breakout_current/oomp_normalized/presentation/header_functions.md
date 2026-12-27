# Adafruit Non Latching Relay Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Relay control

SIGNAL feeds Q1 base via R1. VIN and GND supply the coil driver. X4 shares all three nets.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, Q1.2 (E), R2.1, X4.1 |
| 1 | SIGNAL | R1.1, X4.3 |
| 2 | VIN | C1.1, D1.C, R3.2, X1.1, X4.2 |

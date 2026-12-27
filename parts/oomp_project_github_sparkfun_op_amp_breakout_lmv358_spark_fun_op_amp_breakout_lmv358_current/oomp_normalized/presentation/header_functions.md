# Spark Fun Op Amp Breakout LMV358 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Amplifier I/O

Pin 4 feeds C5. Pin 3 takes OUT from the second LMV358 stage. Pins 1 and 2 supply VCC and GND.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C2.2, IC1.4 (V-), R3.1, R6.1, R7.3 (CW) |
| 4 | IN | C5.1 |
| 3 | OUT | C3.2, IC1.7 (OUT), R4.1 |
| 1 | VCC | C2.1, IC1.8 (V+), R8.1, R9.1 |

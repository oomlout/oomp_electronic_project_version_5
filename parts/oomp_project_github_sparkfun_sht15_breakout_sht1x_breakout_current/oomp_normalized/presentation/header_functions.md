# SHT1x Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · SHT1x serial interface

SCK and DATA go to U1 pins 3 and 2. DATA has a selectable pull-up via SJ1. VCC and GND complete the header.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | DATA | SJ1.2, U1.2 (DATA) |
| 4 | GND | C1.2, U1.1 (GND) |
| 1 | SCK | U1.3 (SCK) |
| 3 | VCC | C1.1, R1.2, U1.4 (VDD) |

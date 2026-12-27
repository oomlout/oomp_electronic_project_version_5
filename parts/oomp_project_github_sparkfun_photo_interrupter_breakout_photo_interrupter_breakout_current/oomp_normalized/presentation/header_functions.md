# Photo Interrupter Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Interrupter output

Read the SIG line from the optical interrupter with VCC and ground.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | R1.P$2 (2), U1.5 |
| 1 | SIG | U1.4 |
| 3 | VCC | U1.1, U1.3 |

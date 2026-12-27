# Roller Encoder Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Roller encoder and button

A and B provide the encoder channels. SWITCH and GND expose the push contact.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | A | SW1.A |
| 1 | B | SW1.B |
| 4 | GND | SW1.C, SW1.S2 |
| 3 | SWITCH | SW1.S1 |

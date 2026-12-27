# Spark Fun Rotary Encoder Illuminated · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Rotary encoder contacts

A and B carry the encoder phases and C is the common contact.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | A | SW1.A, U1.A |
| 1 | B | SW1.B, U1.B |
| 2 | C | SW1.C, U1.C |

## JP2 · Encoder lighting and switch

RED, GREEN, BLUE and COMMON provide RGB contacts alongside SWITCH.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | BLUE | SW1.4 (-B) |
| 1 | COMMON | SW1.5 (+), U1.GND (-) |
| 4 | GREEN | SW1.2 (-G), U1.+G |
| 5 | RED | SW1.1 (-R), U1.+R |
| 3 | SWITCH | SW1.3 (SW), U1.SW |

# Papilio VGA Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Wing power

Pin 1 shares GND with JP3. Pin 3 has only the 3.3V label.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | — |
| 1 | GND | JP3.10, JP3.11, JP3.6, JP3.7, JP3.8 |
| 2 | unconnected-(JP1-Pad2) | — |
| 4 | unconnected-(JP1-Pad4) | — |

## JP2 · VGA controls

Two signals per colour feed the resistor pairs. VSYNC and HSYNC go via R2 and R1.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | BLUE1 | R5.2 |
| 4 | BLUE2 | R8.2 |
| 7 | GREEN1 | R4.2 |
| 5 | GREEN2 | R7.2 |
| 2 | HSYNC | R1.1 |
| 8 | RED1 | R3.2 |
| 6 | RED2 | R6.2 |
| 1 | VSYNC | R2.1 |

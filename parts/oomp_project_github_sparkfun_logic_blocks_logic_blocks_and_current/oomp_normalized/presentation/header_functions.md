# logic Blocks AND · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Logic A

Pin 2 feeds U1 A. Pins 1 and 3 carry VCC and GND.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header/logic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C1.2, C2.2, JP2.6 (3), JP9.3, R1.1, U1.3 (GND) |
| 5 | Net-(JP1-2) | U1.1 (A) |
| 4 | VCC | C1.1, JP2.4 (1), JP9.1, U1.5 (VCC) |

## JP2 · Logic B

Pin 2 feeds U1 B. Pins 1 and 3 carry VCC and GND.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header/logic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | GND | C1.2, C2.2, JP1.6 (3), JP9.3, R1.1, U1.3 (GND) |
| 5 | Net-(JP2-2) | U1.2 (B) |
| 4 | VCC | C1.1, JP1.4 (1), JP9.1, U1.5 (VCC) |

## JP9 · Logic Y

Pin 2 takes filtered Y via R2. Pins 1 and 3 carry VCC and GND.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header/logic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, JP1.6 (3), JP2.6 (3), R1.1, U1.3 (GND) |
| 2 | Net-(C2-Pad1) | C2.1, R2.2 |
| 1 | VCC | C1.1, JP1.4 (1), JP2.4 (1), U1.5 (VCC) |

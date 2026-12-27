# Li Power Boost Converter · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP7 · Supply input

Feed the input rail · Exposes GND, VIN

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, C4.2, JP1.1, JP3.1, R4.1, R6.1, U1.11 (PAD), U1.12 (PAD), U1.13 (PAD), U1.14 (PAD), U1.15 (PAD) and 2 more in the pin evidence |
| 2 | VIN | C1.1, C2.1, JP3.2, L1.P$2 (2), R3.2, U1.5 (VIN), U1.6 (EN), U1.8 (PS) |

## JP1 · Power rails

Exposes GND, VCC

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C3.2, C4.2, JP3.1, JP7.1, R4.1, R6.1, U1.11 (PAD), U1.12 (PAD), U1.13 (PAD), U1.14 (PAD), U1.15 (PAD) and 2 more in the pin evidence |
| 2 | VCC | C3.1, R5.2, R7.2, U1.2 (VOUT) |

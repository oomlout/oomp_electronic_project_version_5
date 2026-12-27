# weather bit · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J6 · Signal access

Exposes 3.3V, GND, TEMP_DAT · connects to U2 micro:bit

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C2.1, D1.C, D3.C, D4.C, J4.1, J8.2, J9.3, J9.3-2 (3), J10.4 (VCC), J10.4-2 (VCC), R1.2 and 11 more in the pin evidence |
| 3 | GND | C1.2, C2.2, D2.A, D5.A, D6.A, J4.3, J5.2, J7.2, J8.1, J9.4, J9.4-2 (4), J10.5 (CTS) and 18 more in the pin evidence |
| 2 | TEMP_DAT | J4.2, R11.2, TP9.P$1 (1), U2.P$18 (P12), U2.P$23 (P13) |

## J7 · Signal access

Exposes GND, SOIL_DAT, SOIL_PWR · connects to U2 micro:bit

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, D2.A, D5.A, D6.A, J4.3, J5.2, J6.3, J8.1, J9.4, J9.4-2 (4), J10.5 (CTS) and 18 more in the pin evidence |
| 3 | SOIL_DAT | J5.3, TP19.P$1 (1), U2.P$2 (P0), U2.P$3 (P0), U2.P$4 (P0), U2.P$5 (P0) |
| 1 | SOIL_PWR | J5.1, TP5.P$1 (1), U2.P$26 (P16) |

# Spark Fun GNSS NEO M9 N · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · Mode select

D_SEL and GND are selectable at J4. Check opposite pad and shunt state.

[Highlight B26](functional_blocks.html#B26) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | D_SEL | U$8.12 (4E), U$8.13 (1E), U$8.5 (2E), U$8.6 (3E), U1.2 (D_SEL), U4.2 (A) |
| 3 | GND | B1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, D1.1, D3.2, E1.1 (GND) and 30 more in the pin evidence |
| 1 | Net-(J4-Pad1) | R6.1 |

## J2 · Safe mode

GND to U$15. ~{SAFE} to U1.

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | B1.-, C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, D1.1, D3.2, E1.1 (GND) and 30 more in the pin evidence |
| 2 | ~{SAFE} | R2.1, U1.1 (~{SAFEBOOT}) |

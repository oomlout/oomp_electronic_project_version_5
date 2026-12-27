# Shifting micro SD · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Level-shifted microSD lines

DI and DO reach U1 B2 and B4. Two unnamed contacts reach B1 and B3. CD reaches JP2.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CD | JP2.CD2 |
| 5 | DI | U1.12 (B2) |
| 3 | DO | U1.10 (B4) |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, JP2.GND, JP2.GND1 (SHIELD), JP2.GND3 (SHIELD), U1.7 (GND), U2.2 (GND) |
| 6 | Net-(U1-B1) | U1.13 (B1) |
| 4 | Net-(U1-B3) | U1.11 (B3) |
| 7 | VCC | C1.1, C3.1, R3.2, U1.14 (VCCB), U2.1 (IN), U2.3 (EN) |

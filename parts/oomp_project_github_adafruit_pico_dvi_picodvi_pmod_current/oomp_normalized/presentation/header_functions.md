# picodvi pmod · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** missing schematic export

## J1 · DVI data and clock

PMOD_D0, PMOD_D1, PMOD_D2 and PMOD_CK each have positive and negative contacts.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | /PMOD_D2+ | C1.2 |
| 2 | /PMOD_D1+ | C2.2 |
| 5 | /PMOD_D0+ | C3.2 |
| 6 | /PMOD_CK+ | C4.2 |
| 3 | /PMOD_D2- | C5.2 |
| 4 | /PMOD_D1- | C6.2 |
| 7 | /PMOD_D0- | C7.2 |
| 8 | /PMOD_CK- | C8.2 |
| 9 | GND | C9.1, J2.2, J3.2, J3.5, J3.8, J3.11, J3.17, J3.SH |
| 10 | GND | C9.1, J2.2, J3.2, J3.5, J3.8, J3.11, J3.17, J3.SH |
| 11 | +3V3 | — |
| 12 | +3V3 | — |

## J2 · Power rails

Exposes +5V, GND

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | +5V | C9.2, J3.18 |
| 2 | GND | C9.1, J1.9, J1.10, J3.2, J3.5, J3.8, J3.11, J3.17, J3.SH |

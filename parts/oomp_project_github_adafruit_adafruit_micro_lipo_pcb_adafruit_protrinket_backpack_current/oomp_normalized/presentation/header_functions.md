# Adafruit protrinket backpack · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Battery access

Access the battery connections · Exposes VBAT

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | VBAT | C2.1, CN2.2, JP1.3, U1.3 (VBAT) |
| 2 | VBAT | C2.1, CN2.2, JP1.3, U1.3 (VBAT) |

## JP1 · Battery access

Access the battery connections · Exposes GND, VBAT, VBUS

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, CN2.1, DONE0.C, R3.2, R4.2, U1.2 (VSS) |
| 3 | VBAT | C2.1, CN2.2, JP2.1, JP2.2, U1.3 (VBAT) |
| 1 | VBUS | C1.1, CHG0.A, U1.4 (VDD) |

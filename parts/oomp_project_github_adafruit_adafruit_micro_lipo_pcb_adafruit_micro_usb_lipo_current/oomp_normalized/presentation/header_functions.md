# Adafruit Micro USB Lipo · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Battery access

Access the battery connections · Exposes GND, VBAT

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, CN2.1, JP2.2, LED2.C, R3.2, R4.2, U1.2 (VSS), X1.BASE@1 (GND), X1.BASE@2 (GND), X1.GND, X1.SPRT@1 (GND) and 3 more in the pin evidence |
| 1 | VBAT | C2.1, CN2.2, U1.3 (VBAT) |

## JP2 · Power rails

Exposes GND, VDD

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, CN2.1, JP1.2, LED2.C, R3.2, R4.2, U1.2 (VSS), X1.BASE@1 (GND), X1.BASE@2 (GND), X1.GND, X1.SPRT@1 (GND) and 3 more in the pin evidence |
| 1 | VDD | C1.1, LED1.A, U1.4 (VDD), X1.VBUS |

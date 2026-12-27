# Sparkfun Adjustable Li Po Charger · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Battery access

Access the battery connections · Exposes GND, V_BATT

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | BT1.2 (-), C1.2, C3.2, D2.C, J1.1 (-), J3.GND, J4.2, SW1.10, SW1.11, SW1.12, SW1.7, SW1.8 and 2 more in the pin evidence |
| 1 | V_BATT | BT1.3 (+), C3.1, J1.2 (+), U1.3 (VBAT) |

## J4 · Power rails

Exposes GND, VCC

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | BT1.2 (-), C1.2, C3.2, D2.C, J1.1 (-), J2.2, J3.GND, SW1.10, SW1.11, SW1.12, SW1.7, SW1.8 and 2 more in the pin evidence |
| 1 | VCC | C1.1, D1.A, J3.VBUS, R9.2, U1.4 (VIN) |

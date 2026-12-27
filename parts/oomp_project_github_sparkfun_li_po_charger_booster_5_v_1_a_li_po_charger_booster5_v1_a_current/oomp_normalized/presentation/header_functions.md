# Li Po Charger Booster5 V1 A · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J6 · Control and status

Use the control or status pins · Exposes EN · connects to R2 750K / U2 PAM2401

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | EN | R2.1, U2.2 (EN) |

## J5 · Boost converter output

VCC reaches the PAM2401 OUT pin and GND provides the return.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, C9.2, C10.2, D1.A, D2.A, J1.GND, J2.2, J3.2, J4.1 (2), R1.1 and 6 more in the pin evidence |
| 1 | VCC | C1.1, C2.1, D1.C, D2.C, D3.A, R4.2, U2.7 (OUT) |

## J2 · Charger input

5VIN reaches USB J1 VBUS and U1 VIN alongside GND.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5VIN | C9.1, J1.VBUS, R9.2, U1.4 (VIN) |
| 2 | GND | C1.2, C2.2, C3.2, C9.2, C10.2, D1.A, D2.A, J1.GND, J3.2, J4.1 (2), J5.2, R1.1 and 6 more in the pin evidence |

## J3 · Battery connector access

One pin shares J4 pin 1 with S2 and J7 pin 1. GND provides the return. Check the switch position.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, C9.2, C10.2, D1.A, D2.A, J1.GND, J2.2, J4.1 (2), J5.2, R1.1 and 6 more in the pin evidence |
| 1 | Net-(J4-1) | J4.2 (1), J7.1, S2.1, S2.4 |

## J7 · Battery switch contacts

The pins expose opposite sides of S2 between J4 pin 1 and VBATT. Check the switch and any external link.

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(J4-1) | J3.1, J4.2 (1), S2.1, S2.4 |
| 2 | VBATT | C3.1, C10.1, L1.P$1 (1), R2.2, S2.2, S2.5, U1.3 (VBAT), U2.3 (VIN) |

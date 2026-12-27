# ADXL362 Wake On Shake · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP5 · Battery access

Access the battery connections · Exposes GND, V_BATT

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.2, C4.2, J1.6, JP1.P$6 (GND), JP2.1 (2), JP3.3, Q1.1 (S), R2.1, U1.P$12 (GND), U1.P$13 (GND) and 3 more in the pin evidence |
| 1 | V_BATT | C2.1, JP2.2 (1), Q1.3 (S), R1.1, U3.1 (VIN), U3.3 (EN) |

## JP3 · Switched output and override

VOUT comes from Q1. OVERRIDE reaches the gate through D1. Ground is shared.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, C3.2, C4.2, J1.6, JP1.P$6 (GND), JP2.1 (2), JP5.2, Q1.1 (S), R2.1, U1.P$12 (GND), U1.P$13 (GND) and 3 more in the pin evidence |
| 1 | OVERRIDE | D1.A |
| 2 | VOUT | Q1.5 (D), Q1.6 (D) |

## JP7 · AVR digital I/O

The five pins reach PB0 through PB3 and PD6.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | Net-(U2-PB0) | U2.12 (PB0) |
| 3 | Net-(U2-PB1) | U2.13 (PB1) |
| 2 | Net-(U2-PB2) | U2.14 (PB2) |
| 1 | Net-(U2-PB3) | U2.15 (PB3) |
| 5 | Net-(U2-PD6) | U2.11 (PD6) |

# Electric Imp imp002 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP5 · Control and status

Use the control or status pins · Exposes POWER_EN · connects to U1 imp002

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | POWER_EN | U1.5 (POWER_EN) |

## JP2 · Supply input

Feed the input rail · Exposes GND, VIN

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, JP1.1, JP3.1 (2), JP4.1, R1.1 and 22 more in the pin evidence |
| 2 | VIN | C1.1, D1.C, Q1.2 (S), R5.1, U2.2 (VIN), U2.3 (EN) |

## JP4 · Battery access

Access the battery connections · Exposes GND, VBAT

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, JP1.1, JP2.1, JP3.1 (2), R1.1 and 22 more in the pin evidence |
| 2 | VBAT | JP3.2 (1), Q1.3 (D) |

## JP1 · Module I/O and supplies

Access numbered and lettered module pins together with 3.3V, VDDA and ground.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, C3.1, C4.1, C5.1, C6.1, D2.P$1 (GA), D2.P$2 (RA), L1.P$2 (2), R7.2, SJ1.2, U1.18 (VDD), U1.33 (VDD) and 1 more in the pin evidence |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, JP2.1, JP3.1 (2), JP4.1, R1.1 and 22 more in the pin evidence |
| 10 | PIN_1 | U1.15 (PIN_1) |
| 9 | PIN_2 | U1.16 (PIN_2) |
| 8 | PIN_5 | U1.19 (PIN_5) |
| 7 | PIN_6 | U1.20 (PIN_6) |
| 6 | PIN_7 | U1.21 (PIN_7) |
| 5 | PIN_8 | U1.22 (PIN_8) |
| 4 | PIN_9 | U1.14 (PIN_9) |
| 15 | PIN_A | SJ2.2, U1.8 (PIN_A) |
| 14 | PIN_B | U1.9 (PIN_B) |
| 13 | PIN_C | U1.10 (PIN_C) |
| 12 | PIN_D | U1.11 (PIN_D) |
| 11 | PIN_E | U1.12 (PIN_E) |
| 3 | VDDA | C7.1, C8.1, SJ1.1, U1.34 (VDDA) |

# Adafruit Power Boost 500 C · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Verify Q1 marked MMUN2133LT1G against Eagle technology MUN2114T1 and check R3 against sheet notes.

## JP2 · Power rails

Exposes GND, VDD1

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | B1.1 (-), C1.2, C2.2, C4.2, C5.-, C6.2, CN1.GND, JP1.3, JP1.5, LBO0.C, LED4.C, R2.1 and 25 more in the pin evidence |
| 1 | VDD1 | C6.1, LED3.A, U2.4 (VDD), X2.VBUS |

## JP1 · Power and control

Connect supply rails and control signals · Exposes 5.0V, ENABLE, GND, LBO, VBAT · connects to U1 TPS61090RSAR / R13 340K

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | 5.0V | C2.1, C5.+, CN1.VBUS, PWR0.A, R3.2, R9.2, R11.2, U1.1 (VOUT), U1.15 (VOUT), U1.16 (VOUT), X1.2 |
| 2 | ENABLE | R13.2, U1.11 (EN) |
| 3 | GND | B1.1 (-), C1.2, C2.2, C4.2, C5.-, C6.2, CN1.GND, JP2.2, LBO0.C, LED4.C, R2.1, R4.1 and 24 more in the pin evidence |
| 5 | GND | B1.1 (-), C1.2, C2.2, C4.2, C5.-, C6.2, CN1.GND, JP2.2, LBO0.C, LED4.C, R2.1, R4.1 and 24 more in the pin evidence |
| 4 | LBO | Q1.B, U1.12 (LBO) |
| 1 | VBAT | B1.2 (+), C1.1, C4.1, L1.P$1 (1), Q1.E, R1.2, R13.1, U1.8 (VBAT), U2.3 (VBAT) |

# Adafruit Power Boost 1000 Basic · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Verify T1 marked MMUN2133LT1G against Eagle technology MUN2114T1 and check R3 against sheet notes.

## JP1 · Power and control

Connect supply rails and control signals · Exposes 5.0V, ENABLE, GND, LBO, VBAT · connects to U1 TPS61030RSAR / R13 200K

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | 5.0V | C2.1, C3.1, C6.1, CN1.VBUS, R3.2, R5.1, R9.2, R11.2, U1.1 (VOUT), U1.15 (VOUT), U1.16 (VOUT), X1.2 |
| 3 | ENABLE | R13.2, U1.11 (EN) |
| 2 | GND | B1.1 (-), C1.2, C2.2, C3.2, C4.2, C6.2, CN1.GND, LED1.C, LED2.C, R2.1, R4.1, R10.2 and 14 more in the pin evidence |
| 5 | GND | B1.1 (-), C1.2, C2.2, C3.2, C4.2, C6.2, CN1.GND, LED1.C, LED2.C, R2.1, R4.1, R10.2 and 14 more in the pin evidence |
| 4 | LBO | T1.B, U1.12 (LBO) |
| 1 | VBAT | B1.2 (+), C1.1, C4.1, L1.P$1 (1), R1.2, R13.1, T1.E, U1.8 (VBAT), X2.2 |

# Adafruit Power Boost 1000 C · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Verify T1 marked MMUN2133LT1G against Eagle technology MUN2114T1 and check R3 against sheet notes.

## JP2 · Power and control

Connect supply rails and control signals · Exposes 5.0V, ENABLE, GND, LBO, VBAT, VBUS, VLIPO · connects to U1 TPS61090RSAR / R13 200K

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | 5.0V | C2.1, C6.1, CN1.VBUS, R3.2, R5.1, R9.2, R11.2, U1.1 (VOUT), U1.15 (VOUT), U1.16 (VOUT), X1.2 |
| 4 | ENABLE | R13.2, U1.11 (EN) |
| 5 | GND | B1.1 (-), C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, CN1.GND, CN4.BASE@1 (GND), CN4.BASE@2 (GND), CN4.GND, CN4.SPRT@1 (GND) and 28 more in the pin evidence |
| 7 | GND | B1.1 (-), C1.2, C2.2, C4.2, C6.2, C7.2, C8.2, CN1.GND, CN4.BASE@1 (GND), CN4.BASE@2 (GND), CN4.GND, CN4.SPRT@1 (GND) and 28 more in the pin evidence |
| 6 | LBO | T1.B, U1.12 (LBO) |
| 3 | VBAT | C1.1, C4.1, L1.P$1 (1), R1.2, R13.1, T1.E, U1.8 (VBAT), U2.P$1 (VOUT1), U2.P$20 (VOUT2) |
| 1 | VBUS | C8.1, CHRG/LBO0.A, CN4.VBUS, DONE0.A, R6.2, U2.P$17 (CE), U2.P$18 (VIN1), U2.P$19 (VIN2), U2.P$3 (SEL), U2.P$4 (PROG2), U2.P$9 (/TE) |
| 2 | VLIPO | B1.2 (+), C7.1, U2.P$14 (VBAT1), U2.P$15 (VBAT2), U2.P$16 (VBATSENS) |

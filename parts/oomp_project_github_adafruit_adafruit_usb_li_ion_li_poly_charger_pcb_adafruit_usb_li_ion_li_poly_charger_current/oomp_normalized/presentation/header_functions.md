# Adafruit USB Li Ion Li Poly Charger · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP5 · Battery access

Access the battery connections · Exposes BATT, GND

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | BATT | C1.1 (P$1), CN2.2, CN3.2, JP3.2, U1.P$10 (VBAT2), U1.P$9 (VBAT1) |
| 1 | GND | C1.2 (P$2), C2.2 (P$2), CN1.GND, CN2.1, CN3.1, JP1.1, JP3.1, R4.1, R7.1, RT2.1, U1.P$5 (GND) |

## JP3 · Battery access

Access the battery connections · Exposes BATT, GND

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | BATT | C1.1 (P$1), CN2.2, CN3.2, JP5.2, U1.P$10 (VBAT2), U1.P$9 (VBAT1) |
| 1 | GND | C1.2 (P$2), C2.2 (P$2), CN1.GND, CN2.1, CN3.1, JP1.1, JP5.1, R4.1, R7.1, RT2.1, U1.P$5 (GND) |

## JP1 · Power rails

Exposes 5.0V, GND

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5.0V | C2.1 (P$1), CN1.VBUS, LED1.A, LED2.A, LED3.A, U1.P$1 (VDD1), U1.P$2 (VDD2) |
| 1 | GND | C1.2 (P$2), C2.2 (P$2), CN1.GND, CN2.1, CN3.1, JP3.1, JP5.1, R4.1, R7.1, RT2.1, U1.P$5 (GND) |

## JP6 · Charger status

The two contacts reach STAT1 and STAT2 on U1 for monitoring charge status.

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(U1-STAT1) | R1.1, U1.P$3 (STAT1) |
| 2 | Net-(U1-STAT2) | R2.1, U1.P$4 (STAT2) |

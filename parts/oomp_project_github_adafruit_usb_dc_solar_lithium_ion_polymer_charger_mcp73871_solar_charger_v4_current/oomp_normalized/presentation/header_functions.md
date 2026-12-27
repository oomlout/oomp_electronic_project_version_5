# MCP73871 Solar Charger v4 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · Battery access

Access the battery connections · Exposes BATT, GND

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | BATT | BATT0.1 (2), C2.1, IC1.P$14 (VBAT1), IC1.P$15 (VBAT2), IC1.P$16 (VBAT3) |
| 2 | GND | BATT0.2 (1), C1.2, C2.2, C3.2, C4.-, CN1.GND (GNDBREAK), IC1.P$10 (GND1), IC1.P$11 (GND2), IC1.P$21 (GND3), JP1.1, JP3.2, LOAD0.2 (1) and 5 more in the pin evidence |

## JP1 · Power rails

Exposes GND, VCC

[Highlight B11](functional_blocks.html#B11) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BATT0.2 (1), C1.2, C2.2, C3.2, C4.-, CN1.GND (GNDBREAK), IC1.P$10 (GND1), IC1.P$11 (GND2), IC1.P$21 (GND3), JP3.2, JP4.2, LOAD0.2 (1) and 5 more in the pin evidence |
| 2 | VCC | C3.1, C4.+, D1.C, IC1.P$17 (CE), IC1.P$18 (IN1), IC1.P$19 (IN2), IC1.P$3 (SEL), IC1.P$4 (PROG2), IC1.P$9 (/TE), JP5.2, R1.2, R2.2 and 3 more in the pin evidence |

## JP3 · Signal access

Exposes GND, OUT · connects to IC1 MCP73871 / C1 10uF

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | BATT0.2 (1), C1.2, C2.2, C3.2, C4.-, CN1.GND (GNDBREAK), IC1.P$10 (GND1), IC1.P$11 (GND2), IC1.P$21 (GND3), JP1.1, JP4.2, LOAD0.2 (1) and 5 more in the pin evidence |
| 1 | OUT | C1.1, IC1.P$1 (OUT1), IC1.P$20 (OUT2), LOAD0.1 (2) |

## JP5 · Charger status and low battery

STAT1/LBO and STAT2 from IC1 expose charger status alongside VCC.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(IC1-STAT1/LBO) | CHRG/LBO0.C, IC1.P$8 (STAT1/LBO) |
| 3 | Net-(IC1-STAT2) | DONE0.C, IC1.P$7 (STAT2) |
| 2 | VCC | C3.1, C4.+, D1.C, IC1.P$17 (CE), IC1.P$18 (IN1), IC1.P$19 (IN2), IC1.P$3 (SEL), IC1.P$4 (PROG2), IC1.P$9 (/TE), JP1.2, R1.2, R2.2 and 3 more in the pin evidence |

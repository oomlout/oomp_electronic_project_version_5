# MCP73871 Solar · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. · D2 lands outside the board. Original Eagle terminal groups require a readable source.

## JP4 · Cell access

BATT to IC1. GND to IC1.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | BATT | BATT0.1 (2), C2.1, IC1.P$14 (VBAT1), IC1.P$15 (VBAT2), IC1.P$16 (VBAT3) |
| 2 | GND | BATT0.2 (1), C1.2, C2.2, C3.2, C4.-, CN1.GND, CN1.GNDBREAK, CN4.GND, IC1.P$10 (GND1), IC1.P$11 (GND2), IC1.P$21 (GND3), JP1.1 and 7 more in the pin evidence |

## JP1 · VCC supply

GND to IC1. VCC to IC1.

[Highlight B19](functional_blocks.html#B19) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BATT0.2 (1), C1.2, C2.2, C3.2, C4.-, CN1.GND, CN1.GNDBREAK, CN4.GND, IC1.P$10 (GND1), IC1.P$11 (GND2), IC1.P$21 (GND3), JP3.2 and 7 more in the pin evidence |
| 2 | VCC | C3.1, C4.+, D1.C, D2.2, IC1.P$17 (CE), IC1.P$18 (IN1), IC1.P$19 (IN2), IC1.P$3 (SEL), IC1.P$4 (PROG2), IC1.P$9 (/TE), R2.2, R8.2 and 2 more in the pin evidence |

## JP3 · Load output

GND to IC1. Net-(IC1-OUT1) to IC1.

[Highlight B20](functional_blocks.html#B20) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | BATT0.2 (1), C1.2, C2.2, C3.2, C4.-, CN1.GND, CN1.GNDBREAK, CN4.GND, IC1.P$10 (GND1), IC1.P$11 (GND2), IC1.P$21 (GND3), JP1.1 and 7 more in the pin evidence |
| 1 | Net-(IC1-OUT1) | C1.1, IC1.P$1 (OUT1), IC1.P$20 (OUT2), LOAD0.1 (2) |

## JP2 · Charge status

STAT1/LBO and STAT2 share IC1. Check indicator loads.

[Highlight B21](functional_blocks.html#B21) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(IC1-STAT1/LBO) | CHRG/LBO0.C, IC1.P$8 (STAT1/LBO) |
| 2 | Net-(IC1-STAT2) | DONE0.C, IC1.P$7 (STAT2) |

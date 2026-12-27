# Adafruit DRV8833 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Bridge A outputs

AOUT1 and AOUT2 reach U1 bridge A.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | AOUT1 | U1.2 (A_OUT1) |
| 1 | AOUT2 | U1.4 (A_OUT2) |

## JP3 · Bridge B outputs

BOUT1 and BOUT2 reach U1 bridge B.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | BOUT1 | U1.7 (B_OUT1) |
| 2 | BOUT2 | U1.5 (B_OUT2) |

## JP4 · Current sense

ASEN and BSEN reach R2 and R1. Check SJ1 and SJ2 for shunts.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ASEN | R2.2, SJ1.1, U1.3 (A_ISENSE) |
| 2 | BSEN | R1.2, SJ2.1, U1.6 (B_ISENSE) |

## JP5 · Dual bridge control

AIN1/2 and BIN1/2 control U1. SLEEP and NFAULT share the row with VMOTOR and GND.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 8 | AIN1 | U1.16 (A_IN1) |
| 7 | AIN2 | U1.15 (A_IN2) |
| 4 | BIN1 | U1.9 (B_IN1) |
| 5 | BIN2 | U1.10 (B_IN2) |
| 2 | GND | C1.2, C2.2, C4.2, J1.2, Q1.1 (G), R1.1, R2.1, SJ1.2, SJ2.2, U1.13 (GND), U1.PPAD (GND(THRML)) |
| 3 | NFAULT | U1.8 (NFAULT) |
| 1 | VMOTOR | C1.1, C3.1, C4.1, Q1.2 (S), U1.12 (VM) |
| 6 | ~{SLEEP} | U1.1 (NSLEEP) |

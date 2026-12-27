# Sunny Buddy · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · Sense resistor

Two contacts across R1. Check the shunt before using the sense path.

[Highlight B1](functional_blocks.html#B1) · Physical role `analog/current_sense`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | Net-(C3-+) | C2.1, C3.A (+), C4.A (+), D2.1 (A), JP3.1, R1.2, R2.2, U1.9 (BAT) |
| 2 | SENSE | L1.P$2 (2), R1.1, U1.10 (SENSE) |

## J5 · Battery rail

V_BATT and ground. Check JP3.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.2, C3.C (-), C4.C (-), C6.1, D1.1 (A), J1.GND (GNDBREAK), J1.P$4 (GND), J3.1 (-), J3.NC1 (PAD1), J3.NC2 (PAD2), J4.3 and 5 more in the pin evidence |
| 1 | V_BATT | J3.2 (+), J6.1, JP3.2, R4.1, R5.1 |

## J4 · Charge status

SET, CHRG and FAULT reach the setup and status branches.

[Highlight B24](functional_blocks.html#B24) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | GND | C1.2, C2.2, C3.C (-), C4.C (-), C6.1, D1.1 (A), J1.GND (GNDBREAK), J1.P$4 (GND), J3.1 (-), J3.NC1 (PAD1), J3.NC2 (PAD2), J5.2 and 5 more in the pin evidence |
| 4 | SET | R7.2 (WIPER), U1.2 (VIN_REG) |
| 1 | ~{CHRG} | R4.2, U1.4 (~{CHRG}) |
| 2 | ~{FAULT} | R5.2, U1.5 (~{FAULT}) |

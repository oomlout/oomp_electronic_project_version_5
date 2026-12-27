# LTC4150 BOB · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Current monitor IN side

IN reaches the battery connector and U1 SENSE- on one side of the shunt. GND provides the return.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, JP1.1 (2), JP3.1, JP4.4, R3.1, R6.1, U1.7 (GND) |
| 2 | IN | JP1.2 (1), R1.1, R2.P$1 (1), U1.2 (SENSE-) |

## JP4 · Power and control

Connect supply rails and control signals · Exposes GND, POL, VIO, ~{CLR}, ~{INT}, ~{SHDN} · connects to U1 LTC4150 / R8 47K

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | GND | C1.2, JP1.1 (2), JP2.1, JP3.1, R3.1, R6.1, U1.7 (GND) |
| 3 | POL | R7.1, U1.6 (POL) |
| 1 | VIO | R5.2, R7.2, R9.2 |
| 5 | ~{CLR} | R4.2, SJ1.1, SJ2.2 |
| 2 | ~{INT} | R5.1, SJ1.2, U1.10 (~{INT}) |
| 6 | ~{SHDN} | R8.2, R9.1, SJ3.2 |

## JP3 · Current monitor OUT side

OUT reaches U1 SENSE+ and VDD on the other side of the shunt. GND provides the return.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, JP1.1 (2), JP2.1, JP4.4, R3.1, R6.1, U1.7 (GND) |
| 2 | OUT | C1.1, R1.2, R2.P$2 (2), U1.1 (SENSE+), U1.8 (VDD) |

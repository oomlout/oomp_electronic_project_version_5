# Spark Fun Mini Moto · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Bridge supply

GND and VCC are shared by J1–4, U1 and C1.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.1, J2.1, J3.1, J4.1, J7.7, J7.8, JP1.3, JP2.3, R3.1, U1.5 (GND), U1.GND (PPAD) |
| 2 | VCC | C1.2, J2.2, J3.2, J4.2, R1.2, R2.2, R4.2, R5.2, U1.4 (VCC) |

## J3 · Bridge supply

GND and VCC are shared by J1–4, U1 and C1.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.1, J1.1, J2.1, J4.1, J7.7, J7.8, JP1.3, JP2.3, R3.1, U1.5 (GND), U1.GND (PPAD) |
| 2 | VCC | C1.2, J1.2, J2.2, J4.2, R1.2, R2.2, R4.2, R5.2, U1.4 (VCC) |

## J5 · Bridge outputs

OUT1 and OUT2 connect to U1 and J6 in the same order.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | OUT1 | J6.1, U1.3 (OUT1) |
| 2 | OUT2 | J6.2, U1.1 (OUT2) |

## J7 · Motor bus and fault

Pairs 1/2, 3/4, 5/6 and 7/8 expose FAULT, SDA, SCL and GND. FAULT pulls to VCC via R4.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | GND | C1.1, J1.1, J2.1, J3.1, J4.1, JP1.3, JP2.3, R3.1, U1.5 (GND), U1.GND (PPAD) |
| 8 | GND | C1.1, J1.1, J2.1, J3.1, J4.1, JP1.3, JP2.3, R3.1, U1.5 (GND), U1.GND (PPAD) |
| 5 | SCL | R1.1, U1.10 (SCL) |
| 6 | SCL | R1.1, U1.10 (SCL) |
| 3 | SDA | R2.1, U1.9 (SDA) |
| 4 | SDA | R2.1, U1.9 (SDA) |
| 1 | ~{FAULT} | R4.1, U1.6 (~{FAULT}) |
| 2 | ~{FAULT} | R4.1, U1.6 (~{FAULT}) |

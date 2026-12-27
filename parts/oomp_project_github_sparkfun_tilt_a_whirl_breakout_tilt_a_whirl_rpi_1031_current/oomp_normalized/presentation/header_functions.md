# Tilt A Whirl RPI 1031 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Tilt sensor outputs

Read orientation signals S1 and S2 with 5V and ground.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 5V | R3.2, U1.2 (C1), U1.5 (C2) |
| 3 | GND | R1.1, R2.1, U1.3 (CATHODE) |
| 2 | S1 | R1.2, U1.1 (E1) |
| 1 | S2 | R2.2, U1.4 (E2) |

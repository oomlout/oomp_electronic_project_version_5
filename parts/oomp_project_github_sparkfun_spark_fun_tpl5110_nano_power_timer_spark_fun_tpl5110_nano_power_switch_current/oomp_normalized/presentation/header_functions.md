# Spark Fun TPL5110 Nano Power Switch · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Timer and switched supply

DELAY and DONE expose timer controls alongside the supply, switched output and return.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | DELAY/M_DRIVE | S1.3 (2), SW1.1, SW1.2, SW1.3, SW1.4, SW1.5, SW1.6, U1.3 (DELAY/M_DRV) |
| 3 | DONE | U1.4 (DONE) |
| 1 | GND | J1.1 (-), R1.2, R2.2, R3.2, R4.2, R5.2, R6.1, R7.1, R8.P$2 (2), U1.2 (GND) |
| 4 | GND | J1.1 (-), R1.2, R2.2, R3.2, R4.2, R5.2, R6.1, R7.1, R8.P$2 (2), U1.2 (GND) |
| 6 | VDD | J1.2 (+), Q1.2 (S), S1.1, U1.1 (VDD), U1.6 (EN/ONE_SHOT) |
| 2 | VDD_OUT | JP2.2, Q1.3 (D) |

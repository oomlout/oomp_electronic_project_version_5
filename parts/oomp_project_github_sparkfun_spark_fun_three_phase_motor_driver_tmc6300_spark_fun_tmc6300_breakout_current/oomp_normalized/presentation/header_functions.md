# Spark Fun TMC6300 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Three-phase controls

UH/UL, VH/VL and WH/WL reach U1 alongside VCP and VIO/STDBY.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 6 | UH | R10.2, U1.3 (UH) |
| 7 | UL | R9.2, U1.6 (UL) |
| 1 | VCP | U1.2 (VCP) |
| 4 | VH | R8.2, U1.4 (VH) |
| 8 | VIO/~{STDBY} | S0.2, U1.11 (VIO/~{STDBY}) |
| 5 | VL | R7.2, U1.10 (VL) |
| 2 | WH | R6.2, U1.5 (WH) |
| 3 | WL | R5.2, U1.7 (WL) |

## J2 · Phases and feedback

U, V and W are motor phases. SENSE reaches R15. DIAG reaches the D0 link. VIN and two grounds supply U1.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | DIAG | D0.2, U1.12 (DIAG) |
| 2 | GND | C3.2, C4.2, C5.2, D1.C, R1.1, R5.1, R6.1, R7.1, R8.1, R9.1, R10.1, R14.1 and 5 more in the pin evidence |
| 8 | GND | C3.2, C4.2, C5.2, D1.C, R1.1, R5.1, R6.1, R7.1, R8.1, R9.1, R10.1, R14.1 and 5 more in the pin evidence |
| 6 | SENSE | R15.2, U1.16 (BRUV), U1.20 (BRW) |
| 3 | U | U1.15 (U) |
| 4 | V | U1.17 (V) |
| 1 | VIN | C3.1, C4.1, U1.18 (VS), V0.2 |
| 5 | W | U1.1 (W) |

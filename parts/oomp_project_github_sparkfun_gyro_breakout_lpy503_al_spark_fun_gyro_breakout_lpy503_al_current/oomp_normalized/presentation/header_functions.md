# Spark Fun Gyro Breakout LPY503 AL · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Gyro outputs

XOUT-4X and ZOUT-4X reach U1 directly with VREF, 3.3V and GND.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3.1, C4.A (+), U1.14 (RES), U1.15 (RES), U1.16 (VDD) |
| 2 | GND | C3.2, C4.C (-), C7.1, C8.1, R2.1, R3.1, R4.1, U1.1 (GND) |
| 5 | VREF | R5.1, R8.1, U1.7 (VREF) |
| 3 | XOUT-4X | U1.6 (4XOUTX) |
| 4 | ZOUT-4X | U1.8 (4XOUTZ) |

## JP2 · Gyro taps

Filtered XOUT-1X and ZOUT-1X join HP, PD and ST controls on this row.

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | HP | R4.2, U1.13 (HP) |
| 2 | PD | R3.2, U1.12 (PD) |
| 3 | ST | R2.2, U1.11 (ST) |
| 5 | XOUT-1X | C7.2, R6.2, U1.5 (4XINX) |
| 4 | ZOUT-1X | C8.2, R7.1, U1.9 (4XINZ) |

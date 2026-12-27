# SparkFun Triple Axis Accelerometer Breakout - BMA456 (Qwiic) · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J5 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCX, SDO, SDX, ~{CS} · connects to U1 BMA456 / J2 Qwiic_RA

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C4.1, J0.2 (B), J2.2 (Pin_2), J3.2 (B), J4.2 (Pin_2), J6.3 (C), R2.2, U1.3 (VDDIO), U1.7 (VDD) |
| 1 | GND | C1.2, C4.2, D1.1 (K), J2.1 (Pin_1), J4.1 (Pin_1), R4.1, U1.8 (GND), U1.9 (GND) |
| 4 | SCX | J2.4 (Pin_4), J4.4 (Pin_4), R7.1, U1.12 (SCX) |
| 5 | SDO | J6.2 (B), U1.1 (SDO) |
| 3 | SDX | J2.3 (Pin_3), J4.3 (Pin_3), R1.1, U1.2 (SDX) |
| 6 | ~{CS} | R2.1, U1.10 (~{CS}) |

## J1 · Auxiliary bus and interrupts

ASCL and ASDA expose auxiliary bus lines alongside INT1 and INT2.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header/auxiliary`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ASCL | U1.11 (ASCL) |
| 2 | ASDA | U1.4 (ASDA) |
| 3 | INT1 | U1.5 (INT1) |
| 4 | INT2 | U1.6 (INT2) |

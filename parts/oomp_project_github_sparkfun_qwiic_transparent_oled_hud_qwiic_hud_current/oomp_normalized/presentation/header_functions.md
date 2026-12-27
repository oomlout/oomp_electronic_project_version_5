# Qwiic HUD · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · HUD I²C

SCL and SDA reach J4 and both Qwiic ports. JP1 controls the pull-up paths.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.2, C3.1, C10.1, D1.A, J3.2, J4.4 (VDD), J5.2, JP1.2, L1.P$1 (1), R1.2, U1.4 (~{SHDN}), U1.5 (VIN) |
| 1 | GND | C1.2, C2.1, C3.2, C4.2, C5.2, C6.2, C7.2, C8.1, C9.2, C10.2, J3.1, J4.10 (GND) and 5 more in the pin evidence |
| 4 | SCL | J3.4, J4.8 (SCL), J5.4, R4.2 |
| 3 | SDA | J3.3, J4.9 (SDA), J5.3, R2.2 |

## J1 · HUD reset

RST reaches J4 and the R1 and C1 reset network.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{RST} | C1.1, J4.2 (~{RST}), R1.1 |

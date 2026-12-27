# APDS 9301 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Control and status

Use the control or status pins · Exposes INT · connects to U1 APDS-9301

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | INT | R4.1, U1.P6 (INT) |

## J1 · I²C access

Connect a controller to the clock and data pair · Exposes GND, SCL, SDA, VCC · connects to U1 APDS-9301 / R1 4.7k

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, JP1.1, U1.P2 (GND) |
| 4 | SCL | R1.1, U1.P4 (SCL) |
| 3 | SDA | R2.1, U1.P5 (SDA) |
| 2 | VCC | C1.1, R1.2, R2.2, R3.2, R4.2, U1.P1 (VDD) |

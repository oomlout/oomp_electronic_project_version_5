# Triple axis digital output gyro ITG 3200 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access

Connect a controller to the clock and data pair · Exposes CLKIN, GND, INT, SCL, SDA, VCC, VLOGIC · connects to U1 ITG-32001:1 / R2 DNP

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | CLKIN | JP6.2, U1.1 (CLKIN) |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, JP6.1, SJ1.3, U1.11 (RESV-G), U1.18 (GND) |
| 4 | INT | U1.12 (INT) |
| 7 | SCL | R2.1, U1.23 (SCL) |
| 6 | SDA | R1.1, U1.24 (SDA) |
| 1 | VCC | C2.1, R1.2, R2.2, R3.2, U1.13 (VDD) |
| 2 | VLOGIC | C4.1, U1.8 (VLOGIC) |

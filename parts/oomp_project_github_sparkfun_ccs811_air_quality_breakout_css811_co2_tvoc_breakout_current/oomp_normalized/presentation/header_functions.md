# CSS811 CO2 TVOC Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Control and status

Use the control or status pins · Exposes ~{INT}, ~{RST}, ~{WAKE} · connects to U2 CCS811

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | ~{INT} | U2.3 (~{INT}) |
| 3 | ~{RST} | R2.1, U2.2 (~{RESET}) |
| 1 | ~{WAKE} | R1.2, U2.7 (~{WAKE}) |

## J8 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to U2 CCS811 / R14 4.7k

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C2.1, JP1.2, R2.2, R6.2, R10.2, U2.6 (VDD) |
| 1 | GND | C2.2, JP2.1, R1.1, U2.EP (GND) |
| 4 | SCL | R14.1, U2.10 (SCL) |
| 3 | SDA | R13.1, U2.9 (SDA) |

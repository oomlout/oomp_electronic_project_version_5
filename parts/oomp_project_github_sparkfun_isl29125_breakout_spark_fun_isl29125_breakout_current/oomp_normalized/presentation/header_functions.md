# Spark Fun ISL29125 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · I²C access

Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA, ~{INT} · connects to U1 ISL29125 / R3 10K

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | R1.2, R4.2, SJ2.2 |
| 1 | GND | C1.2, C2.2, U1.3 (GND) |
| 4 | SCL | R3.1, U1.6 (SCL) |
| 3 | SDA | R2.1, U1.4 (SDA) |
| 5 | ~{INT} | R4.1, U1.5 (~{INT}) |

# Spark Fun TEMT6000 Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · Light sensor output

Pins 1–3 carry VCC, GND and S. S reaches U1 emitter and R1 to ground.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | R1.1 |
| 3 | S | R1.2, U1.EMITTER (E1) |
| 1 | VCC | U1.COLLECTOR (C1) |

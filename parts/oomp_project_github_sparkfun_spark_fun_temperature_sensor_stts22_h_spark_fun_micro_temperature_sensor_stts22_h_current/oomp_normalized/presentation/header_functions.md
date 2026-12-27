# Spark Fun Micro Temperature Sensor STTS22 H · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · Control and status

Use the control or status pins · Exposes ~{INT} · connects to U2 STTS22H

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | ~{INT} | R3.1, U2.P2 (~{INT}) |

## J4 · Ground access

Connect the common return · Exposes GND

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, J1.1, LED0.1, TP4.1, U2.P5 (GND), U2.P7 (GND) |

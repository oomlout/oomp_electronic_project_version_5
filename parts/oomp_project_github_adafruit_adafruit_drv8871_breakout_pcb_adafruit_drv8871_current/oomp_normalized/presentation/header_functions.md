# Adafruit DRV8871 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Bridge inputs

Pins 3 and 4 feed DRV8871 IN1 and IN2. Pins 1 and 2 share GND and VMOTOR with X2.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.-, R1.1, U1.1 (GND), U1.7 (PGND), U1.GND, U1.P$1 (GND), U1.P$2 (GND), U1.P$3 (GND), U1.P$4 (GND), X2.2 |
| 3 | IN1 | U1.3 (IN1) |
| 4 | IN2 | U1.2 (IN2) |
| 2 | VMOTOR | C1.1, C2.+, U1.5 (VM), X2.1 |

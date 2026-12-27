# Adafruit AP6302 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** IC1 AP6302 title versus AP3602 IC

## JP1 · Power and control

Connect supply rails and control signals · Exposes 5.0V, GND, VIN, ~{SHDN} · connects to IC1 AP3602

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5.0V | C1.1, IC1.1 (5VO) |
| 3 | GND | C1.2, C2.2, IC1.2 (GND) |
| 4 | VIN | C2.1, IC1.5 (VIN), R1.1 |
| 1 | ~{SHDN} | IC1.3 (~{SHDN}), R1.2 |

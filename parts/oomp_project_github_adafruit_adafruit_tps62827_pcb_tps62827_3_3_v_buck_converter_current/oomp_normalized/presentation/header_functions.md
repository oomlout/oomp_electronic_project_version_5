# Adafruit TPS62827 3.3 V Buck Converter · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Power and control

Connect supply rails and control signals · Exposes 3.3V, EN, GND, VIN · connects to IC2 TPS6282X / R1 100K

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header/power_enable`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C1.1, C3.1, C4.1, L1.P$2 (2), R2.2 |
| 1 | EN | IC2.P$1 (EN), R1.2 |
| 4 | GND | C1.2, C2.2, C3.2, D1.C, IC2.P$4 (GND), R3.1 |
| 2 | VIN | C2.1, IC2.P$6 (VIN), R1.1, R4.2 |

# Adafruit TPS61023 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Power and control

Connect supply rails and control signals · Exposes EN, GND, VDD, VIN · connects to IC1 TPS61023 / R1 100K

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | EN | IC1.2 (EN), R1.2 |
| 3 | GND | C1.2, C2.2, C3.2, IC1.4 (GND), R3.2 |
| 2 | VDD | C1.1, C3.1, IC1.6 (VOUT), R2.1 |
| 4 | VIN | C2.1, IC1.3 (VIN), L1.P$1 (1), R1.1 |

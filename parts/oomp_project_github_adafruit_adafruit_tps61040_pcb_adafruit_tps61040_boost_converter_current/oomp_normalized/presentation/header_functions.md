# Adafruit TPS61040 Boost Converter · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Power and control

Connect supply rails and control signals · Exposes EN, GND, V+, VIN · connects to R1 100K / U1 TPS61040

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | EN | R1.2, U1.4 (SHDN) |
| 4 | GND | C1.2, C2.2, R3.1, U1.2 (GND) |
| 3 | V+ | C1.1, C3.1, D1.C, R2.2 |
| 2 | VIN | C2.1, L1.P$1 (1), R1.1, U1.5 (VIN) |

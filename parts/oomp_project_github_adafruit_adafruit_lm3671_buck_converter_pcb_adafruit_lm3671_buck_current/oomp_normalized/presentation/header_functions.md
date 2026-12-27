# Adafruit LM3671 Buck · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Power and control

Connect supply rails and control signals · Exposes 3.3V, EN, GND, VIN · connects to R1 100K / U1 LM3671MF-3.3/NOPB

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C1.1, L1.2, U1.4 (FB) |
| 1 | EN | R1.2, U1.3 (EN) |
| 4 | GND | C1.2, C2.2, U1.2 (GND) |
| 2 | VIN | C2.1, R1.1, U1.1 (VIN) |

# Adafruit MPM3610 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Power and control

Connect supply rails and control signals · Exposes 3.3V, EN, GND, VIN · connects to IC1 MPM3610 / R1 75K

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C1.1, IC1.7 (OUT), IC1.8 (OUT), IC1.9 (OUT), R2.1 |
| 1 | EN | IC1.17 (EN), R1.2 |
| 4 | GND | C1.2, C2.2, IC1.12 (PGND), IC1.13 (PGND), IC1.14 (PGND), IC1.3 (AGND), R3.2 |
| 2 | VIN | C2.1, IC1.16 (IN), R1.1 |

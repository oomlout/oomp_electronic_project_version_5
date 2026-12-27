# AP3429 3.3 Buck · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Verify L1 marked SDER041H-2R2MS against the NRH2412T package before reuse.

## JP1 · Power and control

Connect supply rails and control signals · Exposes 3.3V, EN, GND, VIN · connects to IC1 VREG_BUCK_5PIN_AP3429/A / R1 100K

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C1.1, C3.1, L1.2, R2.2 |
| 1 | EN | IC1.1 (EN), R1.2 |
| 4 | GND | C1.2, C2.2, C3.2, IC1.2 (GND), R3.1 |
| 2 | VIN | C2.1, IC1.4 (VIN), R1.1 |

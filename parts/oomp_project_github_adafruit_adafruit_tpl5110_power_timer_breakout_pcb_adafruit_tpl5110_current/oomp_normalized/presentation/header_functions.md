# Adafruit TPL5110 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Timer and switched supply

DELAY and DONE expose timer controls alongside the supply, switched output and return.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | DELAY | SJ1.2, SW1.A (P), SW1.A' (P1), U2.3 (DELAY) |
| 5 | DONE | R2.2, U2.4 (DONE) |
| 2 | GND | C1.2, R1.1, R2.1, U2.2 (GND), VR1.3 (E) |
| 4 | PWROUT | Q1.3 (D), SJ2.2 |
| 1 | VDD | C1.1, Q1.2 (S), SW1.B (S), SW1.B' (S1), U2.1 (VDD), U2.6 (EN) |

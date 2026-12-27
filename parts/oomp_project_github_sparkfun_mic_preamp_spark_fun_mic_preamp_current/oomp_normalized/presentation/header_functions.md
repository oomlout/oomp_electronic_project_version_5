# Spark Fun Mic Preamp · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Dynamic mic input

DYNAMIC_+ couples to Q1 base via C5. Pin 1 is GND.

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | DYNAMIC_+ | C5.2 (-) |
| 1 | GND | C4.2 (-), J1.BARREL (GND), J1.SPRING (GNDBREAK), JP2.1, JP3.1, JP4.2, Q1.3 (E) |

## JP2 · Electret mic input

ELECTRET_+ takes bias from R3 and couples through C2 and C1 to Q1 base. Pin 1 is GND.

[Highlight B6](functional_blocks.html#B6) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | ELECTRET_+ | C2.2 (-), R3.P$2 (2) |
| 1 | GND | C4.2 (-), J1.BARREL (GND), J1.SPRING (GNDBREAK), JP1.1, JP3.1, JP4.2, Q1.3 (E) |

## JP3 · Switched preamp power

VCC reaches S1 before LED1 and R1. GND reaches Q1 emitter.

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C4.2 (-), J1.BARREL (GND), J1.SPRING (GNDBREAK), JP1.1, JP2.1, JP4.2, Q1.3 (E) |
| 2 | VCC | S1.1 (O) |

## JP4 · Preamp output

OUTPUT_+ couples via C3 from Q1 collector. The same net reaches J1 PWR.

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C4.2 (-), J1.BARREL (GND), J1.SPRING (GNDBREAK), JP1.1, JP2.1, JP3.1, Q1.3 (E) |
| 1 | OUTPUT_+ | C3.2 (-), J1.BREAK (PWR) |

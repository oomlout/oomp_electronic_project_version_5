# Spark Fun MOSFET Power Controller · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · Load supply

Pin 2 is V_BATT. Pin 1 returns via Q1 and shares BH4.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | OUT- | BH4.P$1, JP4.2, Q1.5 (D), Q1.6 (D), Q1.7 (D), Q1.8 (D) |
| 2 | V_BATT | BH3.P$1, JP1.2 (1), JP4.1 |

## JP5 · Trigger

Pin 2 drives R1 from TRIG+. Pin 1 is GND.

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | BH2.P$1, JP1.1 (2), JP3.2, Q1.1 (S), Q1.2 (S), Q1.3 (S), R2.2 |
| 2 | TRIG+ | BH1.P$1, JP3.1, R1.1 |

# Spark Fun micro SD Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Pin adapter

Adapt between contact patterns · Exposes CD1, CS, DI, DO, GND, SCK, VCC · connects to U1 microSD

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | CD1 | U1.CD2 |
| 1 | CS | U1.2 (CS) |
| 2 | DI | U1.3 (DI) |
| 6 | DO | U1.7 (DO) |
| 5 | GND | U1.6 (GND), U1.GND1 (SHIELD1), U1.GND2 (SHIELD2) |
| 4 | SCK | U1.5 (SCK) |
| 3 | VCC | U1.4 (VCC) |

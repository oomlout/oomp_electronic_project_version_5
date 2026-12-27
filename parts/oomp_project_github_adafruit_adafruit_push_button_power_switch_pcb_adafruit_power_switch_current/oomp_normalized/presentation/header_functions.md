# Adafruit Power Switch · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## CN1 · Signal access

Exposes +18V, GND, KILL, OUT · connects to R4 1K / Q2 POWER PFET

[Highlight B4](functional_blocks.html#B4) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | +18V | CN2.4, IC1.14 (VDD), Q2.2 (S) |
| 2 | GND | C1.2, CN2.2, IC1.1 (I0), IC1.2 (I1), IC1.5 (I0), IC1.6 (I1), IC1.7 (VSS), LED0.C, Q1.E |
| 1 | KILL | CN2.1, R4.1 |
| 3 | OUT | CN2.3, Q2.3 (D), R1.2 |

## CN2 · Signal access

Exposes +18V, GND, KILL, OUT · connects to R4 1K / Q2 POWER PFET

[Highlight B5](functional_blocks.html#B5) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | +18V | CN1.4, IC1.14 (VDD), Q2.2 (S) |
| 2 | GND | C1.2, CN1.2, IC1.1 (I0), IC1.2 (I1), IC1.5 (I0), IC1.6 (I1), IC1.7 (VSS), LED0.C, Q1.E |
| 1 | KILL | CN1.1, R4.1 |
| 3 | OUT | CN1.3, Q2.3 (D), R1.2 |

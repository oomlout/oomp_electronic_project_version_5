# RFID Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP5 · Pin adapter

Adapt between contact patterns · Exposes ANT1, ANT2, CP, RES · connects to U1 RFID

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | ANT1 | U1.3 (ANT) |
| 4 | ANT2 | U1.4 (ANT) |
| 5 | CP | U1.5 (CP) |
| 1 | Net-(U1-GND) | U1.1 (GND) |
| 2 | RES | U1.2 (RES) |

## JP4 · Digital I/O

Connect external digital inputs or outputs · Exposes D0, D1, FORM, READ, TIR · connects to U1 RFID

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | D0 | U1.9 (D0) |
| 3 | D1 | U1.8 (D1) |
| 2 | FORM | U1.7 (FORM) |
| 6 | Net-(U1-VCC) | U1.11 (VCC) |
| 5 | READ | U1.10 (READ) |
| 1 | TIR | U1.6 (TIR) |

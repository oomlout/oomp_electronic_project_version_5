# Papilio Button LED Wing · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Power rails

Exposes 3.3V, GND

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | S1.3 (2), S2.3 (2), S3.3 (2), S4.3 (2) |
| 1 | GND | LED1.C, LED2.C, LED3.C, LED4.C, R5.1, R6.1, R7.1, R8.1 |
| 2 | unconnected-(JP1-Pad2) | — |
| 4 | unconnected-(JP1-Pad4) | — |

## JP2 · Digital I/O

Connect external digital inputs or outputs · Exposes LED1, LED2, LED3, LED4, PB1, PB2, PB3 and more · connects to S1 Button 1 / S2 Button 2

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 7 | LED1 | R1.2 |
| 5 | LED2 | R2.2 |
| 3 | LED3 | R3.2 |
| 1 | LED4 | R4.2 |
| 8 | PB1 | R5.2, S1.1 |
| 6 | PB2 | R6.2, S2.1 |
| 4 | PB3 | R7.2, S3.1 |
| 2 | PB4 | R8.2, S4.1 |

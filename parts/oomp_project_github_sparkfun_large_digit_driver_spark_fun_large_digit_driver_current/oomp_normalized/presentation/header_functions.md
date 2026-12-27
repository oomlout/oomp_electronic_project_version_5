# Spark Fun Large Digit Driver · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP13 · Digit shift input

SER_IN reaches U1 alongside CLOCK, LATCH, 5V, 12V and GND.

[Highlight B22](functional_blocks.html#B22) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 5V | JP2.5, U1.1 (VCC), U1.7 (~{CLR}) |
| 1 | 12V | JP2.6, JP11.1, JP12.1 |
| 4 | CLOCK | JP2.3, U1.15 (SRCK) |
| 6 | GND | JP2.1, U1.16 (GND), U1.8 (~{G}) |
| 5 | LATCH | JP2.2, U1.10 (RCK) |
| 3 | SER_IN | U1.2 (SER_IN) |

## JP2 · Digit shift output

SER_OUT reaches U1 alongside CLOCK, LATCH, 5V, 12V and GND.

[Highlight B23](functional_blocks.html#B23) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | 5V | JP13.2, U1.1 (VCC), U1.7 (~{CLR}) |
| 6 | 12V | JP11.1, JP12.1, JP13.1 |
| 3 | CLOCK | JP13.4, U1.15 (SRCK) |
| 1 | GND | JP13.6, U1.16 (GND), U1.8 (~{G}) |
| 2 | LATCH | JP13.5, U1.10 (RCK) |
| 4 | SER_OUT | U1.9 (SER_OUT) |

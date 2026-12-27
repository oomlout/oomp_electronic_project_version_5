# Adafruit TRRS Jack Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · Pin adapter

Adapt between contact patterns · Exposes LEFT, LEFT_SW, RIGHT, RIGHT_SW, RING, SLEEVE · connects to X1 TRRS_2SWITCH_PJ332A

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | LEFT | X1.4 (TIP) |
| 4 | LEFT_SW | X1.6 (TIP_SW) |
| 2 | RIGHT | X1.3 (RING2) |
| 3 | RIGHT_SW | X1.5 (R2_SW) |
| 6 | RING | X1.2 (RING1) |
| 1 | SLEEVE | X1.1 (RING) |

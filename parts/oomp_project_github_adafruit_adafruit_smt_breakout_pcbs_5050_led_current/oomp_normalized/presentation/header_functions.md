# 5050 LED · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP1 · RGB LED contacts

N$1 through N$3 reach the blue, red and green anodes on LED1 and corresponding cathodes on LED2.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | N$1 | LED1.3 (BLUE_A), LED2.4 (BLUE_C) |
| 2 | N$2 | LED1.2 (RED_A), LED2.5 (RED_C) |
| 3 | N$3 | LED1.1 (GREEN_A), LED2.6 (GREEN_C) |

## JP2 · RGB LED contacts

N$4 through N$6 reach the blue, red and green cathodes on LED1 and corresponding anodes on LED2.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | N$4 | LED1.4 (BLUE_C), LED2.3 (BLUE_A) |
| 2 | N$5 | LED1.5 (RED_C), LED2.2 (RED_A) |
| 3 | N$6 | LED1.6 (GREEN_C), LED2.1 (GREEN_A) |

# Spark Fun Qwiic Micro Barometer LPS28 DFW · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Ground access

Connect the common return · Exposes GND

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, J2.1, R4.1, R5.1, TP1.1, U1.5 (GND), U1.7 (LID) |

## J3 · Control and status

Use the control or status pins · Exposes INT · connects to U1 LPS28DFW

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | INT | U1.4 (INT) |

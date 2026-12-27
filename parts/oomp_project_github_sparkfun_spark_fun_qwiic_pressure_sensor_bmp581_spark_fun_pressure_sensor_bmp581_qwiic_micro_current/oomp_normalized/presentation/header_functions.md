# Spark Fun Pressure Sensor BMP581 Qwiic Micro · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Control and status

Use the control or status pins · Exposes INT · connects to U1 BMP581

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | INT | U1.7 (INT) |

## J3 · Ground access

Connect the common return · Exposes GND

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, J1.1, R4.1, R5.1, TP1.1, U1.3 (GND), U1.8 (GND), U1.9 (GND) |

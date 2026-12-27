# Spark Fun Qwiic Micro Accelerometer BMA400 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J2 · Ground access

Connect the common return · Exposes GND

[Highlight B9](functional_blocks.html#B9) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C1.2, C2.2, J1.1, R1.1, R4.1, TP1.1, U1.8 (GND), U1.9 (GND) |

## J3 · Control and status

Use the control or status pins · Exposes INT1 · connects to U1 BMA400

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | INT1 | U1.5 (INT1) |

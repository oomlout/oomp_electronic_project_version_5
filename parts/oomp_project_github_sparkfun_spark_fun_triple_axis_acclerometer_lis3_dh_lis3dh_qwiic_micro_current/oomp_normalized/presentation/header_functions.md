# LIS3DH Qwiic Micro · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J1 · Control and status

Use the control or status pins · Exposes INT1 · connects to U1 LIS3DH

[Highlight B7](functional_blocks.html#B7) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | INT1 | U1.11 (INT1) |

## J5 · Ground access

Connect the common return · Exposes GND

[Highlight B8](functional_blocks.html#B8) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | GND | C3.2, C4.2, D1.1 (K), J2.1 (Pin_1), JP3.1 (A), TP8.1, U1.10 (RES), U1.12 (GND), U1.5 (GND) |

# ATX Power Connector Breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · Power rails

Exposes 5V, 12V, GND

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | ATX_POWER_CONNECTOR0.5V, J2.1, J4.1 |
| 4 | 12V | ATX_POWER_CONNECTOR0.12V, J1.2, J4.4 |
| 2 | GND | ATX_POWER_CONNECTOR0.GND@1 (GND), ATX_POWER_CONNECTOR0.GND@2 (GND), J1.1, J2.2, J4.2, J4.3 |
| 3 | GND | ATX_POWER_CONNECTOR0.GND@1 (GND), ATX_POWER_CONNECTOR0.GND@2 (GND), J1.1, J2.2, J4.2, J4.3 |

## J4 · Power rails

Exposes 5V, 12V, GND

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 5V | ATX_POWER_CONNECTOR0.5V, J2.1, J3.1 |
| 4 | 12V | ATX_POWER_CONNECTOR0.12V, J1.2, J3.4 |
| 2 | GND | ATX_POWER_CONNECTOR0.GND@1 (GND), ATX_POWER_CONNECTOR0.GND@2 (GND), J1.1, J2.2, J3.2, J3.3 |
| 3 | GND | ATX_POWER_CONNECTOR0.GND@1 (GND), ATX_POWER_CONNECTOR0.GND@2 (GND), J1.1, J2.2, J3.2, J3.3 |

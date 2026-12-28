<!-- atlas-category:start -->
# LED current-limiting resistor · Arduino Fio

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0420 · 82f4ff

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_fio_v3_arduino_fio_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0015/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_fio_v3_arduino_fio_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 330 | 1 → Net-(D1-PadA), 2 → ASSOCIATE | Only D1 and R1 share Net-(D1-PadA) | [B8](../../../functional_block_indicator_activity/example/example_0676/README.md) |
| R2 | 330 | 1 → Net-(D2-PadA), 2 → Net-(TP1-1) | Only D2 and R2 share Net-(D2-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0674/README.md) |
| R3 | 330 | 1 → Net-(D3-PadA), 2 → Net-(TP2-1) | Only D3 and R3 share Net-(D3-PadA) | [B6](../../../functional_block_indicator_activity/example/example_0675/README.md) |
| R9 | 470 | 1 → CHARGE_STAT, 2 → Net-(D4-PadC) | Only D4 and R9 share Net-(D4-PadC) | [B9](../../../functional_block_indicator_activity/example/example_0677/README.md) |
| R7 | 330 | 1 → TXLED, 2 → Net-(D5-PadA) | Only D5 and R7 share Net-(D5-PadA) | [B10](../../../functional_block_indicator_activity/example/example_0673/README.md) |
| R10 | 330 | 1 → D17, 2 → Net-(D6-PadA) | Only D6 and R10 share Net-(D6-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0672/README.md) |
| R13 | 330 | 1 → Net-(LED1-PadA), 2 → 3.3V | Only LED1 and R13 share Net-(LED1-PadA) | [B7](../../../functional_block_indicator_status_power/example/example_0270/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

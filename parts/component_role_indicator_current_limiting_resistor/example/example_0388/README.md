<!-- atlas-category:start -->
# LED current-limiting resistor · Red Board Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0388 · 789ec8

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_red_board_plus_red_board_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_plus_red_board_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R16 | 4.7k | 1 → Net-(D2-PadA), 2 → VCC | Only D2 and R16 share Net-(D2-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0640/README.md) |
| R12 | 4.7k | 1 → Net-(D3-PadA), 2 → VCC | Only D3 and R12 share Net-(D3-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0641/README.md) |
| R1 | 4.7k | 1 → SCK, 2 → Net-(LED1-PadA) | Only LED1 and R1 share Net-(LED1-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0639/README.md) |
| R2 | 10k | 1 → Net-(LED2-PadA), 2 → VCC | Only LED2 and R2 share Net-(LED2-PadA) | [B4](../../../functional_block_indicator_status_power/example/example_0260/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

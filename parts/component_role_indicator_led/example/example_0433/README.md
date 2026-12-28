<!-- atlas-category:start -->
# Indicator LED · Red Board Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0433 · 789ec8

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_red_board_plus_red_board_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_plus_red_board_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D2 | GREEN | A → Net-(D2-PadA), C → TX-O | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0640/README.md) |
| D3 | YELLOW | A → Net-(D3-PadA), C → RX-I | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0641/README.md) |
| LED1 | Blue | A → Net-(LED1-PadA), C → GND | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0639/README.md) |
| LED2 | GREEN | A → Net-(LED2-PadA), C → GND | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_status_power/example/example_0260/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

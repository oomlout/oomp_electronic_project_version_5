<!-- atlas-category:start -->
# Indicator LED · Danger Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0549 · 9831a2

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_danger_shield_danger_shield_current/README.md) · [Board pattern](../../../board_pattern_input_shield/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_danger_shield_danger_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | Red | A → VCC, K → Net-(LED1-C) | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_status_power/example/example_0287/README.md) |
| LED2 | Yellow | A → D5, K → Net-(LED2-C) | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0729/README.md) |
| LED3 | Yellow | A → D6, K → Net-(LED3-C) | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0730/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

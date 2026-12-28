<!-- atlas-category:start -->
# Indicator LED · electric imp shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0681 · ba2ca5

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_electric_imp_shield_electric_imp_shield_current/README.md) · [Board pattern](../../../board_pattern_radio_shield_uart/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_electric_imp_shield_electric_imp_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | RED | A → Net-(LED1-PadA), C → ACTIVITY | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0817/README.md) |
| LED2 | YELLOW | A → Net-(LED2-PadA), C → LINK | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0818/README.md) |
| LED3 | GREEN | A → Net-(LED3-PadA), C → GND | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_status_power/example/example_0314/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

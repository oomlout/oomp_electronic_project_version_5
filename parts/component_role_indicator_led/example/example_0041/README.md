<!-- atlas-category:start -->
# Indicator LED · Pioneer Kit Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0041 · 0cf8dd

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_pioneer_io_t_kit_shield_pioneer_kit_shield_current/README.md) · [Board pattern](../../../board_pattern_shield/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pioneer_io_t_kit_shield_pioneer_kit_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | RED | A → 3.3V, C → Net-(LED1-PadC) | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_status_power/example/example_0311/README.md) |
| LED2 | RED | A → Net-(JP8-DIO5), C → Net-(LED2-PadC) | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0370/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

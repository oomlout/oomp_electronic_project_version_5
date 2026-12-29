<!-- atlas-category:start -->
# Indicator LED · Battery Block

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0302 · 544594

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_edison_battery_block_battery_block_current/README.md) · [Board pattern](../../../board_pattern_power_battery_charger/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_battery_block_battery_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | RED | A → Net-(D1-PadA), C → Net-(U1-STAT) | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0553/README.md) |
| D2 | BLUE | A → Net-(D2-PadA), C → Net-(D2-PadC) | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0552/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# Indicator LED · MG2639 Cellular Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0878 · f40de6

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_mg2639_cellular_shield_mg2639_cellular_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_cellular/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mg2639_cellular_shield_mg2639_cellular_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | RED | A → 3.8V, C → Net-(D1-PadC) | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_status_power/example/example_0353/README.md) |
| D2 | YELLOW | A → GPS_FIX, C → Net-(D2-PadC) | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0940/README.md) |
| D3 | GREEN | A → Net-(U3-RSSI_LED), C → Net-(D3-PadC) | Two-terminal LED in an indicator circuit | [B1](../../../functional_block_indicator_activity/example/example_0939/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

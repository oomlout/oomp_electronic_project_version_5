<!-- atlas-category:start -->
# Input bypass capacitor · BLM Badge

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0514 · e2dc2f

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_adafruit_blm_badge_pcb_blm_badge_current/README.md) · [Board pattern](../../../board_pattern_controller_badge/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_blm_badge_pcb_blm_badge_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → VBUS, 2 → GND | Recorded association with U1 at IN on VBUS | [B10](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0060/README.md) |
| C5 | 10uF | 1 → VBAT, 2 → GND | Inferred association with IC1 at VIN on VBAT | [B2](../../../functional_block_power_supply_switching_converter_boost_tps61023/example/example_0004/README.md) |
| C7 | 10uF | 1 → VBAT, 2 → GND | Inferred association with IC1 at VIN on VBAT | [B2](../../../functional_block_power_supply_switching_converter_boost_tps61023/example/example_0004/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# Input bypass capacitor · MicroSD Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0469 · cf81ae

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_adafruit_micro_sd_breakout_board_microsd_current/README.md) · [Board pattern](../../../board_pattern_storage_sd_card/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_micro_sd_breakout_board_microsd_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with IC2 at VIN on VCC | [B2](../../../functional_block_power_supply_linear_regulator_lp298/example/example_0002/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

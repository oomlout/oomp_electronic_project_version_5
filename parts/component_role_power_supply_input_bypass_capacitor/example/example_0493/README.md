<!-- atlas-category:start -->
# Input bypass capacitor · Adafruit Pi Cowbell Camera Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0493 · db9d54

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_camera_breakout_pcb_adafruit_pi_cowbell_camera_breakout_current/README.md) · [Board pattern](../../../board_pattern_host_shield_camera/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_camera_breakout_pcb_adafruit_pi_cowbell_camera_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at IN on 3.3V | [B5](../../../functional_block_power_supply_linear_regulator_vregsot23/example/example_0007/README.md) |
| C2 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at IN on 3.3V | [B5](../../../functional_block_power_supply_linear_regulator_vregsot23/example/example_0007/README.md) |
| C12 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at IN on 3.3V | [B6](../../../functional_block_power_supply_linear_regulator_vregsot23/example/example_0008/README.md) |
| C4 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at IN on 3.3V | [B6](../../../functional_block_power_supply_linear_regulator_vregsot23/example/example_0008/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit Pi Cowbell Camera Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0527 · db9d54

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_camera_breakout_pcb_adafruit_pi_cowbell_camera_breakout_current/README.md) · [Board pattern](../../../board_pattern_host_shield_camera/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_camera_breakout_pcb_adafruit_pi_cowbell_camera_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C13 | 10uF | 1 → 1.5V, 2 → GND | Recorded association with U1 at OUT on 1.5V | [B5](../../../functional_block_power_supply_linear_regulator_vregsot23/example/example_0007/README.md) |
| C14 | 10uF | 1 → 1.5V, 2 → GND | Recorded association with U1 at OUT on 1.5V | [B5](../../../functional_block_power_supply_linear_regulator_vregsot23/example/example_0007/README.md) |
| C8 | 0.1uF | 1 → 1.5V, 2 → GND | Recorded association with U1 at OUT on 1.5V | [B5](../../../functional_block_power_supply_linear_regulator_vregsot23/example/example_0007/README.md) |
| C9 | 1.0uF | 1 → 1.5V, 2 → GND | Recorded association with U1 at OUT on 1.5V | [B5](../../../functional_block_power_supply_linear_regulator_vregsot23/example/example_0007/README.md) |
| C10 | 10uF | 1 → 2.8V, 2 → GND | Recorded association with U2 at OUT on 2.8V | [B6](../../../functional_block_power_supply_linear_regulator_vregsot23/example/example_0008/README.md) |
| C3 | 10uF | 1 → 2.8V, 2 → GND | Recorded association with U2 at OUT on 2.8V | [B6](../../../functional_block_power_supply_linear_regulator_vregsot23/example/example_0008/README.md) |
| C6 | 0.1uF | 1 → 2.8V, 2 → GND | Recorded association with U2 at OUT on 2.8V | [B6](../../../functional_block_power_supply_linear_regulator_vregsot23/example/example_0008/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# Output bypass capacitor · ADXL362 Wake On Shake

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0628 · fd0a22

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_wake_on_shake_adxl362_wake_on_shake_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_acceleration/example/example_0032/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_wake_on_shake_adxl362_wake_on_shake_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VOUT on 3.3V | [B3](../../../functional_block_power_supply_linear_regulator_adp160/example/example_0003/README.md) |
| C4 | .1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VOUT on 3.3V | [B3](../../../functional_block_power_supply_linear_regulator_adp160/example/example_0003/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

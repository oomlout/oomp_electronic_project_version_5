<!-- atlas-category:start -->
# Output bypass capacitor · MAX30105 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0297 · 7adc1c

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_max30105_particle_sensor_breakout_max30105_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0155/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_max30105_particle_sensor_breakout_max30105_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 0.1uF | 1 → 1.8V, 2 → GND | Recorded association with U1 at OUT on 1.8V | [B4](../../../functional_block_power_supply_linear_regulator_sp6214/example/example_0006/README.md) |
| C4 | 4.7uF | 1 → 1.8V, 2 → GND | Recorded association with U1 at OUT on 1.8V | [B4](../../../functional_block_power_supply_linear_regulator_sp6214/example/example_0006/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

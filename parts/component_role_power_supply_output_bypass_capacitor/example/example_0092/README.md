<!-- atlas-category:start -->
# Output bypass capacitor · A111 Pulsed Radar Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0092 · 259aa0

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_pulsed_radar_breakout_a111_a111_pulsed_radar_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_spi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_pulsed_radar_breakout_a111_a111_pulsed_radar_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 1.0uF | 1 → 1.8V, 2 → GND | Recorded association with U2 at OUT on 1.8V | [B2](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0028/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# Regulating element · L86-M33 GNSS

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0794 · f7d9d3

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_soldered_electronics_gnss_gps_l86_m33_breakout_hardware_design_sensor_gnss_l86m33_current/README.md) · [Board pattern](../../../board_pattern_gnss_uart/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_gnss_gps_l86_m33_breakout_hardware_design_sensor_gnss_l86m33_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | SE5218 | 1 → Net-(U3-EN), 2 → GND, 3 → Net-(U3-EN), 5 → 3V3 | Primary device in power supply/linear regulator | [B6](../../../functional_block_power_supply_linear_regulator/example/example_0037/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

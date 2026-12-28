<!-- atlas-category:start -->
# Output bypass capacitor · L86-M33 GNSS

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0609 · f7d9d3

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_soldered_electronics_gnss_gps_l86_m33_breakout_hardware_design_sensor_gnss_l86m33_current/README.md) · [Board pattern](../../../board_pattern_gnss_uart/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_gnss_gps_l86_m33_breakout_hardware_design_sensor_gnss_l86m33_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 2u2 | 1 → GND, 2 → 3V3 | Recorded association with U3 at VOUT on 3V3 | [B6](../../../functional_block_power_supply_linear_regulator/example/example_0037/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

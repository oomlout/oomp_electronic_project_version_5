<!-- atlas-category:start -->
# Output bypass capacitor · BMP388 Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0186 · 4b1a72

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_soldered_electronics_pressure_temperature_sensor_bmp388_breakout_hardware_design_sensor_pressure_temp_bmp388_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_atmospheric_pressure/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_pressure_temperature_sensor_bmp388_breakout_hardware_design_sensor_pressure_temp_bmp388_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 2u2 | 1 → GND, 2 → 3V3 | Recorded association with U3 at VOUT on 3V3 | [B5](../../../functional_block_power_supply_linear_regulator/example/example_0033/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

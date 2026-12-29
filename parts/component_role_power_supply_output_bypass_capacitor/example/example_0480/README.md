<!-- atlas-category:start -->
# Output bypass capacitor · APDS-9960 Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0480 · c5614e

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_soldered_electronics_color_and_gesture_sensor_apds_9960_breakout_hardware_design_sensor_color_gesture_apds9960_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_gesture/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_color_and_gesture_sensor_apds_9960_breakout_hardware_design_sensor_color_gesture_apds9960_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 2.2uF | 1 → GND, 2 → 3V3 | Recorded association with U3 at VOUT on 3V3 | [B5](../../../functional_block_power_supply_linear_regulator/example/example_0035/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

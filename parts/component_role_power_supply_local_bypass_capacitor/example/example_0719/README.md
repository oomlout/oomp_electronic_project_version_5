<!-- atlas-category:start -->
# Local bypass capacitor · APDS-9960 Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0719 · c5614e

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_soldered_electronics_color_and_gesture_sensor_apds_9960_breakout_hardware_design_sensor_color_gesture_apds9960_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_gesture/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_color_and_gesture_sensor_apds_9960_breakout_hardware_design_sensor_color_gesture_apds9960_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 1uF | 1 → GND, 2 → 3V3 | Recorded association with U1 at VDD on 3V3 | [B6](../../../functional_block_sensor_optical_apds9960/example/example_0006/README.md) |
| C2 | 68uF | 1 → 3V3, 2 → GND | Recorded association with U1 at VDD on 3V3 | [B6](../../../functional_block_sensor_optical_apds9960/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

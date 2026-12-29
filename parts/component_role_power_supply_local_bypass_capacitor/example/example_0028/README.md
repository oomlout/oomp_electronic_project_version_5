<!-- atlas-category:start -->
# Local bypass capacitor · Simple Light Sensor

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0028 · 0924a4

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_soldered_electronics_simple_light_sensor_board_hardware_design_sensor_light_simple_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_ambient_light/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_simple_light_sensor_board_hardware_design_sensor_light_simple_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 0.1uF | 1 → GND, 2 → 5V | Recorded association with U1 at VCC on 5V | [B1](../../../functional_block_analog_comparator_adjustable_lm393/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit L3 GD20 H Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0013 · 03f763

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_l3_gd20_breakout_pcb_adafruit_l3_gd20_h_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_angular_velocity/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_l3_gd20_breakout_pcb_adafruit_l3_gd20_h_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uF | 1 → GND, 2 → +3V3 | Recorded association with IC1 at VOUT on +3V3 | [B5](../../../functional_block_power_supply_linear_regulator_mic5225/example/example_0002/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit BNO055

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0264 · 6dc38a

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bno055_breakout_pcb_adafruit_bno055_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_orientation/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bno055_breakout_pcb_adafruit_bno055_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C6 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at OUT on 3.3V | [B3](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0012/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

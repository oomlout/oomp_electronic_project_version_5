<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit ADXL326

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0169 · 43ba0d

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_analog_accelerometers_pcbs_adafruit_adxl326_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_acceleration/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_analog_accelerometers_pcbs_adafruit_adxl326_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → +3V3, 2 → GND | Recorded association with IC2 at VOUT on +3V3 | [B3](../../../functional_block_power_supply_linear_regulator_3_3_volt_lp298x/example/example_0001/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

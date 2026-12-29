<!-- atlas-category:start -->
# Regulating element · Adafruit ADXL377

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0170 · 345eb1

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_analog_accelerometers_pcbs_adafruit_adxl377_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_acceleration/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_analog_accelerometers_pcbs_adafruit_adxl377_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | RT9193 | 1 → VIN, 2 → GND, 3 → VIN, 5 → 3.3V | Primary device in power supply/linear regulator/rt9193 | [B2](../../../functional_block_power_supply_linear_regulator_rt9193/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit ICM20948

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0460 · bc601f

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_icm20948_pcb_adafruit_icm20948_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0016/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_icm20948_pcb_adafruit_icm20948_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C6 | 10uF | 1 → 1.8V, 2 → GND | Recorded association with U1 at OUT on 1.8V | [B6](../../../functional_block_power_supply_linear_regulator_mic522518/example/example_0001/README.md) |
| C7 | 0.1uF | 1 → 1.8V, 2 → GND | Inferred association with U1 at OUT on 1.8V | [B6](../../../functional_block_power_supply_linear_regulator_mic522518/example/example_0001/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

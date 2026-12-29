<!-- atlas-category:start -->
# Output bypass capacitor · Adaruit ICM20649

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0018 · 06265c

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_icm20649_pcb_adaruit_icm20649_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_six_axis/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_icm20649_pcb_adaruit_icm20649_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C6 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at OUT on 3.3V | [B5](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0043/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

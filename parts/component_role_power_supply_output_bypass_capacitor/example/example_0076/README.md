<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit MLX90640

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0076 · 1c73f5

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_mlx90640_pcb_adafruit_mlx90640_ir_thermal_camera_current/README.md) · [Board pattern](../../../board_pattern_sensor_temperature_thermal_array/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_mlx90640_pcb_adafruit_mlx90640_ir_thermal_camera_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B4](../../../functional_block_power_supply_linear_regulator_3_3_volt_ap2112k/example/example_0002/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# Local bypass capacitor · SparkFun Qwiic MLX90640

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0274 · 4c5606

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_ir_array_mlx90640_sparkfun_mlx90640_qwiic_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_temperature_thermal_array/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_ir_array_mlx90640_sparkfun_mlx90640_qwiic_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDD on 3.3V | [B2](../../../functional_block_sensor_thermal_infrared_array_mlx90640/example/example_0002/README.md) |
| C2 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDD on 3.3V | [B2](../../../functional_block_sensor_thermal_infrared_array_mlx90640/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

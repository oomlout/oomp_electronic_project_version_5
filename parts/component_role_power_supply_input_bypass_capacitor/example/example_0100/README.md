<!-- atlas-category:start -->
# Input bypass capacitor · ESP32 BLDC Motor Driver

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0100 · 2ae693

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_brushless_motor_driver_esp32_bldc_motor_driver_current/README.md) · [Board pattern](../../../board_pattern_driver_bldc/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_brushless_motor_driver_esp32_bldc_motor_driver_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 1.0uF | 1 → 5V, 2 → GND | Recorded association with U2 at IN on 5V | [B14](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0086/README.md) |
| C12 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U2 at IN on 5V | [B14](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0086/README.md) |
| C13 | 10uF | 1 → 5V, 2 → GND | Inferred association with U6 at VIN on 5V | [B69](../../../functional_block_power_supply_switching_converter/example/example_0004/README.md) |
| C14 | 10uF | 1 → 5V, 2 → GND | Inferred association with U6 at VIN on 5V | [B69](../../../functional_block_power_supply_switching_converter/example/example_0004/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

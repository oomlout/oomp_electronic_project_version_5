<!-- atlas-category:start -->
# Regulating element · ESP32 BLDC Motor Driver

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0135 · 2ae693

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_brushless_motor_driver_esp32_bldc_motor_driver_current/README.md) · [Board pattern](../../../board_pattern_driver_bldc/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_brushless_motor_driver_esp32_bldc_motor_driver_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | 3.3V | 1 → 5V, 2 → GND, 3 → Net-(U2-EN), 5 → 3.3V | Primary device in power supply/linear regulator/ap2112k | [B14](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0086/README.md) |
| U6 | AP63357 | P$1 → 5V, P$2 → MOTOR_EN, P$3 → FB, P$4 → GND, P$5 → 3.3V_PG, P$6 → BST, P$7 → SW, P$8 → GND, P$9 → SW | Primary device in power supply/switching converter | [B69](../../../functional_block_power_supply_switching_converter/example/example_0004/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

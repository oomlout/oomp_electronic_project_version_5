<!-- atlas-category:start -->
# Input bypass capacitor · Spark Fun Data Logger Io T

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0079 · 1fc599

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_data_logger_io_t_spark_fun_data_logger_io_t_current/README.md) · [Board pattern](../../../board_pattern_data_logger_esp32/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_data_logger_io_t_spark_fun_data_logger_io_t_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 0.1uF | 1 → VIN, 2 → GND | Recorded association with U3 at IN on VIN | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0084/README.md) |
| C9 | 2.2uF | 1 → VIN, 2 → GND | Recorded association with U3 at IN on VIN | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0084/README.md) |
| C21 | 2.2uF | 1 → VIN, 2 → GND | Recorded association with U8 at IN on VIN | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0085/README.md) |
| C22 | 2.2uF | 1 → VIN, 2 → GND | Recorded association with U8 at IN on VIN | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0085/README.md) |
| C24 | 2.2uF | 1 → VIN, 2 → GND | Recorded association with U8 at IN on VIN | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0085/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun Data Logger Io T

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0081 · 1fc599

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_data_logger_io_t_spark_fun_data_logger_io_t_current/README.md) · [Board pattern](../../../board_pattern_data_logger_esp32/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_data_logger_io_t_spark_fun_data_logger_io_t_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C13 | 2.2uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at OUT on 3.3V | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0084/README.md) |
| C14 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at OUT on 3.3V | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0084/README.md) |
| C1 | 2.2uF | 1 → 3.3V_SW, 2 → GND | Recorded association with U8 at OUT on 3.3V_SW | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0085/README.md) |
| C2 | 0.1uF | 1 → 3.3V_SW, 2 → GND | Recorded association with U8 at OUT on 3.3V_SW | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0085/README.md) |
| C26 | 2.2uF | 1 → 3.3V_SW, 2 → GND | Recorded association with U8 at OUT on 3.3V_SW | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0085/README.md) |
| C27 | 0.1uF | 1 → 3.3V_SW, 2 → GND | Recorded association with U8 at OUT on 3.3V_SW | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0085/README.md) |
| C8 | 2.2uF | 1 → 3.3V_SW, 2 → GND | Recorded association with U8 at OUT on 3.3V_SW | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0085/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun Data Logger Io T 9 DOF

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0439 · b4395f

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_data_logger_io_t_9_do_f_spark_fun_data_logger_io_t_9_dof_current/README.md) · [Board pattern](../../../board_pattern_data_logger_esp32/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_data_logger_io_t_9_do_f_spark_fun_data_logger_io_t_9_dof_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C18 | 2.2uF | 1 → 3.3V_SW, 2 → GND | Recorded association with U3 at OUT on 3.3V_SW | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0128/README.md) |
| C19 | 0.1uF | 1 → 3.3V_SW, 2 → GND | Recorded association with U3 at OUT on 3.3V_SW | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0128/README.md) |
| C20 | 2.2uF | 1 → 3.3V_SW, 2 → GND | Recorded association with U3 at OUT on 3.3V_SW | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0128/README.md) |
| C6 | 2.2uF | 1 → 3.3V_SW, 2 → GND | Recorded association with U3 at OUT on 3.3V_SW | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0128/README.md) |
| C7 | 0.1uF | 1 → 3.3V_SW, 2 → GND | Recorded association with U3 at OUT on 3.3V_SW | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0128/README.md) |
| C14 | 2.2uF | 1 → 3.3V, 2 → GND | Recorded association with U6 at OUT on 3.3V | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0129/README.md) |
| C15 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U6 at OUT on 3.3V | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0129/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

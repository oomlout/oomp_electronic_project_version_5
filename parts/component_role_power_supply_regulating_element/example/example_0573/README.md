<!-- atlas-category:start -->
# Regulating element · Spark Fun Data Logger Io T 9 DOF

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0573 · b4395f

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_data_logger_io_t_9_do_f_spark_fun_data_logger_io_t_9_dof_current/README.md) · [Board pattern](../../../board_pattern_data_logger_esp32/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_data_logger_io_t_9_do_f_spark_fun_data_logger_io_t_9_dof_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | 3.3V | 1 → VIN, 2 → GND, 3 → PWREN, 5 → 3.3V_SW | Primary device in power supply/linear regulator/ap2112k | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0128/README.md) |
| U6 | 3.3V | 1 → VIN, 2 → GND, 3 → VIN, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112k | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0129/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

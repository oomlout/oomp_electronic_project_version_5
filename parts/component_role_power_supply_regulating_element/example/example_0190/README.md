<!-- atlas-category:start -->
# Regulating element · Spark Fun Artemis Open Log

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0190 · 3b0b72

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_open_log_artemis_spark_fun_artemis_open_log_current/README.md) · [Board pattern](../../../board_pattern_data_logger_artemis/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_open_log_artemis_spark_fun_artemis_open_log_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U14 | 1.8V/100mA | 1 → 3.3V, 2 → GND, 3 → ICM_PWR, 5 → 1.8V | Primary device in power supply/linear regulator/sp6214 | [B12](../../../functional_block_power_supply_linear_regulator_sp6214/example/example_0003/README.md) |
| U3 | 3.3V | 1 → VIN, 2 → GND, 3 → VREG_EN, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112k | [B10](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0091/README.md) |
| U4 | 3.3V | 1 → VIN, 2 → GND, 3 → QWIIC_PWR, 5 → QWIIC_3.3V | Primary device in power supply/linear regulator/ap2112k | [B11](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0092/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

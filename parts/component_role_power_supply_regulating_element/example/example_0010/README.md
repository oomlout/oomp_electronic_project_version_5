<!-- atlas-category:start -->
# Regulating element · Spark Fun Watershed Monitor

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0010 · 02bc7c

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_watershed_monitor_spark_fun_watershed_monitor_current/README.md) · [Board pattern](../../../board_pattern_data_logger_environment/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_watershed_monitor_spark_fun_watershed_monitor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | AP3429A | 1 → 3V3_EN, 2 → GND, 3 → Net-(L1-1), 4 → Net-(U2-VIN), 5 → Net-(U2-FB) | Primary device in power supply/switching converter | [B89](../../../functional_block_power_supply_switching_converter/example/example_0003/README.md) |
| U7 | 1.8V/100mA | 1 → VOUT, 2 → GND, 3 → VOUT, 5 → 1.8V | Primary device in power supply/linear regulator/sp6214 | [B11](../../../functional_block_power_supply_linear_regulator_sp6214/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

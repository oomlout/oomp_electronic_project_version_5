<!-- atlas-category:start -->
# Regulating element · Spark Fun MAX30101 Qwiic

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0361 · 733f16

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_photodetector_breakout_max30101_qwiic_spark_fun_max30101_qwiic_current/README.md) · [Board pattern](../../../board_pattern_sensor_heart_rate_optical/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_photodetector_breakout_max30101_qwiic_spark_fun_max30101_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | 1.8V/100mA | 1 → 3.3V, 2 → GND, 3 → 3.3V, 4 → GND, 5 → 1.8V | Primary device in power supply/linear regulator/sp6214 | [B5](../../../functional_block_power_supply_linear_regulator_sp6214/example/example_0005/README.md) |
| U3 | PAM2401 | 1 → Net-(U3-LX), 2 → 3.3V, 3 → 3.3V, 4 → GND, 5 → Net-(U3-FB), 7 → 5V, 8 → GND | Primary device in power supply/switching converter/boost/pam2401 | [B1](../../../functional_block_power_supply_switching_converter_boost_pam2401/example/example_0002/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

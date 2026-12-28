<!-- atlas-category:start -->
# Regulating element · Spark Fun RTK EVK

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0007 · 01de2e

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_evk_spark_fun_rtk_evk_current/README.md) · [Board pattern](../../../board_pattern_gnss_reference_station/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_evk_spark_fun_rtk_evk_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U12 | AP7361C-33 | 1 → 3.3V_SW2, 4 → GND, 5 → Net-(U12-EN), 8 → 5V, EP → GND | Primary device in power supply/linear regulator | [B11](../../../functional_block_power_supply_linear_regulator/example/example_0038/README.md) |
| U3 | XC6222B331MR-G | 1 → 5V, 2 → GND, 3 → Net-(U3-EN), 5 → 3.3V_SW | Primary device in power supply/linear regulator/xc6222 | [B12](../../../functional_block_power_supply_linear_regulator_xc6222/example/example_0001/README.md) |
| U6 | XC6222B331MR-G | 1 → 5V, 2 → GND, 3 → 5V, 5 → 3.3V | Primary device in power supply/linear regulator/xc6222 | [B13](../../../functional_block_power_supply_linear_regulator_xc6222/example/example_0002/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

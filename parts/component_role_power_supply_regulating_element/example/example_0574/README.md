<!-- atlas-category:start -->
# Regulating element · Reference Station

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0574 · b441a6

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_reference_station_reference_station_current/README.md) · [Board pattern](../../../board_pattern_gnss_reference_station/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_reference_station_reference_station_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | XC6222B331MR-G | 1 → 5V, 2 → GND, 3 → PWREN, 5 → 3.3V_SW | Primary device in power supply/linear regulator/xc6222 | [B9](../../../functional_block_power_supply_linear_regulator_xc6222/example/example_0007/README.md) |
| U6 | XC6222B331MR-G | 1 → 5V, 2 → GND, 3 → 5V, 5 → 3.3V | Primary device in power supply/linear regulator/xc6222 | [B10](../../../functional_block_power_supply_linear_regulator_xc6222/example/example_0008/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# Regulating element · SparkFun Arduino Pro Mini 328

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0281 · 59779d

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_arduino_pro_mini_328_arduino_pro_mini_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_spi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_arduino_pro_mini_328_arduino_pro_mini_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | MIC5205 | 1 → RAW, 2 → GND, 3 → RAW, 5 → Net-(U2-OUT) | Primary device in power supply/linear regulator/mic5205 | [B7](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0007/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

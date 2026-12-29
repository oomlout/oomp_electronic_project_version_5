<!-- atlas-category:start -->
# Regulating element · BME280-Breakout_v10

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0836 · 543deb

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_watterott_bme280_breakout_bme280_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_multi_parameter/example/example_0018/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_bme280_breakout_bme280_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC2 | LDO-TS9011-3V3 | 1 → GND, 2 → VCC, 3 → VCCIO | Primary device in power supply/linear regulator | [B2](../../../functional_block_power_supply_linear_regulator/example/example_0149/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

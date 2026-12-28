<!-- atlas-category:start -->
# Regulating element · OpenLog

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0266 · 51fca1

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_open_log_openlog_current/README.md) · [Board pattern](../../../board_pattern_data_logger_serial/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_open_log_openlog_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | 3.3V MIC5205 | 1 → RAW, 2 → GND, 3 → RAW, 5 → 3.3V | Primary device in power supply/linear regulator/mic5205 | [B5](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0006/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

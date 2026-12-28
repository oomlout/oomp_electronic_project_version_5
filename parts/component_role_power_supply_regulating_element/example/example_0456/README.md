<!-- atlas-category:start -->
# Regulating element · Datalogger Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0456 · 92bf95

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current/README.md) · [Board pattern](../../../board_pattern_data_logger_rtc/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | MCP1700-330 | 1 → GND, 2 → +5V, 3 → +3V3 | Primary device in power supply/linear regulator/mcp1700 | [B5](../../../functional_block_power_supply_linear_regulator_mcp1700/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

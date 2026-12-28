<!-- atlas-category:start -->
# Input bypass capacitor · Datalogger Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0329 · 92bf95

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current/README.md) · [Board pattern](../../../board_pattern_data_logger_rtc/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 100uF/6V | + → +5V, - → GND | Recorded association with IC1 at IN on +5V | [B5](../../../functional_block_power_supply_linear_regulator_mcp1700/example/example_0001/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

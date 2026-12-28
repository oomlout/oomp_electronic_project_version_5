<!-- atlas-category:start -->
# Input bypass capacitor · SMT Datalogger Shield Rev B

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0081 · 20dabe

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_b_current/README.md) · [Board pattern](../../../board_pattern_data_logger_rtc/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_b_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 0.1uF | 1 → +5V, 2 → GND | Recorded association with U3 at IN on +5V | [B6](../../../functional_block_power_supply_linear_regulator_mic5225/example/example_0007/README.md) |
| C6 | 10uF | 1 → +5V, 2 → GND | Recorded association with U3 at IN on +5V | [B6](../../../functional_block_power_supply_linear_regulator_mic5225/example/example_0007/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

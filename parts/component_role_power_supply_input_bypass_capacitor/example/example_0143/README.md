<!-- atlas-category:start -->
# Input bypass capacitor · Spark Fun Artemis Open Log

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0143 · 3b0b72

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_open_log_artemis_spark_fun_artemis_open_log_current/README.md) · [Board pattern](../../../board_pattern_data_logger_artemis/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_open_log_artemis_spark_fun_artemis_open_log_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 1.0uF | 1 → VIN, 2 → GND | Recorded association with U3 at IN on VIN | [B10](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0091/README.md) |
| C54 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U14 at IN on 3.3V | [B12](../../../functional_block_power_supply_linear_regulator_sp6214/example/example_0003/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

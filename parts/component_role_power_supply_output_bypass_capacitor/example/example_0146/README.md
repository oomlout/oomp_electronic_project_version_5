<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun Artemis Open Log

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0146 · 3b0b72

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_open_log_artemis_spark_fun_artemis_open_log_current/README.md) · [Board pattern](../../../board_pattern_data_logger_artemis/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_open_log_artemis_spark_fun_artemis_open_log_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 2.2uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at OUT on 3.3V | [B10](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0091/README.md) |
| C52 | 0.1uF | 1 → 1.8V, 2 → GND | Recorded association with U14 at OUT on 1.8V | [B12](../../../functional_block_power_supply_linear_regulator_sp6214/example/example_0003/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

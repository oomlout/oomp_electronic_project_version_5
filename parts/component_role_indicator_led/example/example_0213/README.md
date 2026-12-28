<!-- atlas-category:start -->
# Indicator LED · Spark Fun Artemis Open Log

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0213 · 3b0b72

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_open_log_artemis_spark_fun_artemis_open_log_current/README.md) · [Board pattern](../../../board_pattern_data_logger_artemis/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_open_log_artemis_spark_fun_artemis_open_log_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D11 | Yellow | A → Net-(D11-PadA), C → ARTEMIS_RX0 | Two-terminal LED in an indicator circuit | [B7](../../../functional_block_indicator_activity/example/example_0478/README.md) |
| D12 | GREEN | A → Net-(D12-PadA), C → ARTEMIS_TX0 | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0476/README.md) |
| D2 | Yellow | A → 5V, C → Net-(D2-PadC) | Two-terminal LED in an indicator circuit | [B8](../../../functional_block_indicator_activity/example/example_0479/README.md) |
| D9 | BLUE | A → Net-(D9-PadA), C → GND | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0475/README.md) |
| LED1 | RED | A → Net-(LED1-PadA), C → GND | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_activity/example/example_0477/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

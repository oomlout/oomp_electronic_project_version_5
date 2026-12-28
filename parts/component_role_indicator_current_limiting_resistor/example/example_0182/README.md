<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Artemis Open Log

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0182 · 3b0b72

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_open_log_artemis_spark_fun_artemis_open_log_current/README.md) · [Board pattern](../../../board_pattern_data_logger_artemis/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_open_log_artemis_spark_fun_artemis_open_log_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R24 | 1k | 1 → Net-(D11-PadA), 2 → 3.3V | Only D11 and R24 share Net-(D11-PadA) | [B7](../../../functional_block_indicator_activity/example/example_0478/README.md) |
| R25 | 1k | 1 → Net-(D12-PadA), 2 → 3.3V | Only D12 and R25 share Net-(D12-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0476/README.md) |
| R5 | 1k | 1 → CHG_LED, 2 → Net-(D2-PadC) | Only D2 and R5 share Net-(D2-PadC) | [B8](../../../functional_block_indicator_activity/example/example_0479/README.md) |
| R23 | 1k | 1 → Net-(D9-PadA), 2 → STATLED | Only D9 and R23 share Net-(D9-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0475/README.md) |
| R22 | 1k | 1 → Net-(LED1-PadA), 2 → PWR_LED | Only LED1 and R22 share Net-(LED1-PadA) | [B6](../../../functional_block_indicator_activity/example/example_0477/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

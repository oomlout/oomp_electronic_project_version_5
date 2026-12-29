<!-- atlas-category:start -->
# Indicator LED · Spark Fun Digi XBee Development Board

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0531 · 938029

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_development_board_spark_fun_digi_xbee_development_board_current/README.md) · [Board pattern](../../../board_pattern_adapter_carrier/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_development_board_spark_fun_digi_xbee_development_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D2 | RED | A → Net-(D2-PadA), C → PLED | Two-terminal LED in an indicator circuit | [B8](../../../functional_block_indicator_status_power/example/example_0283/README.md) |
| D3 | BLUE | A → Net-(D3-PadA), C → ALED | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_activity/example/example_0715/README.md) |
| D4 | Yellow | A → Net-(D4-PadA), C → RLED | Two-terminal LED in an indicator circuit | [B9](../../../functional_block_indicator_activity/example/example_0718/README.md) |
| D7 | Yellow | A → Net-(D7-PadA), C → Net-(U4-STAT) | Two-terminal LED in an indicator circuit | [B10](../../../functional_block_indicator_activity/example/example_0716/README.md) |
| D8 | GREEN | A → Net-(D8-PadA), C → IOLED | Two-terminal LED in an indicator circuit | [B7](../../../functional_block_indicator_activity/example/example_0717/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

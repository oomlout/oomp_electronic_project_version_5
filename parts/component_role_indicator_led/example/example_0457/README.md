<!-- atlas-category:start -->
# Indicator LED · Spark Fun Micro View USB

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0457 · 7ffbf1

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_micro_view_usb_programmer_spark_fun_micro_view_usb_current/README.md) · [Board pattern](../../../board_pattern_programmer_usb_uart/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_view_usb_programmer_spark_fun_micro_view_usb_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | GREEN | A → Net-(D1-PadA), C → GND | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_status_power/example/example_0266/README.md) |
| D2 | RED | A → Net-(D2-PadA), C → TXLED | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0660/README.md) |
| D3 | Yellow | A → Net-(D3-PadA), C → RXLED | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_activity/example/example_0661/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

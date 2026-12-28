<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Micro View USB

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0411 · 7ffbf1

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_micro_view_usb_programmer_spark_fun_micro_view_usb_current/README.md) · [Board pattern](../../../board_pattern_programmer_usb_uart/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_view_usb_programmer_spark_fun_micro_view_usb_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 1K | 1 → Net-(D1-PadA), 2 → 5V | Only D1 and R5 share Net-(D1-PadA) | [B4](../../../functional_block_indicator_status_power/example/example_0266/README.md) |
| R4 | 1K | 1 → Net-(D2-PadA), 2 → 5V | Only D2 and R4 share Net-(D2-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0660/README.md) |
| R3 | 1K | 1 → Net-(D3-PadA), 2 → 5V | Only D3 and R3 share Net-(D3-PadA) | [B6](../../../functional_block_indicator_activity/example/example_0661/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

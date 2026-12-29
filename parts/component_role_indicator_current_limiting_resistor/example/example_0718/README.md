<!-- atlas-category:start -->
# LED current-limiting resistor · Serial Basic CH340G

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0718 · dac161

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_serial_basic_breakout_ch340_g_serial_basic_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0023/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_serial_basic_breakout_ch340_g_serial_basic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 330 | 1 → Net-(D1-PadA), 2 → VCC | Only D1 and R3 share Net-(D1-PadA) | [B6](../../../functional_block_indicator_activity_dual_buffered_rx/example/example_0001/README.md) |
| R2 | 1K | 1 → Net-(D2-PadA), 2 → VCC | Only D2 and R2 share Net-(D2-PadA) | [B6](../../../functional_block_indicator_activity_dual_buffered_rx/example/example_0001/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

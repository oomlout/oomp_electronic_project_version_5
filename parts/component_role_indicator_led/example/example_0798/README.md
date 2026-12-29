<!-- atlas-category:start -->
# Indicator LED · Serial Basic CH340G

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0798 · dac161

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_serial_basic_breakout_ch340_g_serial_basic_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0023/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_serial_basic_breakout_ch340_g_serial_basic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | GREEN | A → Net-(D1-PadA), C → TXO | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_activity_dual_buffered_rx/example/example_0001/README.md) |
| D2 | Yellow | A → Net-(D2-PadA), C → Net-(U4A-Y) | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_activity_dual_buffered_rx/example/example_0001/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

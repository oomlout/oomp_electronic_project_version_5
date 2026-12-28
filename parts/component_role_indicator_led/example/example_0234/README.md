<!-- atlas-category:start -->
# Indicator LED · FTDI Smart Basic

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0234 · 40d394

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_ftdi_smart_basic_ftdi_smart_basic_current/README.md) · [Board pattern](../../../board_pattern_usb_uart_multiplexer/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ftdi_smart_basic_ftdi_smart_basic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | GREEN | A → Net-(D1-PadA), C → RXLED | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0500/README.md) |
| D2 | RED | A → Net-(D2-PadA), C → TXLED | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0502/README.md) |
| D4 | GREEN | A → SELECT, C → Net-(D4-PadC) | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0501/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# Indicator LED · FTDI Basic 3.3 V

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0393 · 701cca

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_ftdi_basic_breakout_3_3_v_ftdi_basic_3_3_v_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ftdi_basic_breakout_3_3_v_ftdi_basic_3_3_v_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | Red | A → Net-(LED1-PadA), C → TXLED | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0609/README.md) |
| LED2 | Green | A → Net-(LED2-PadA), C → RXLED | Two-terminal LED in an indicator circuit | [B1](../../../functional_block_indicator_activity/example/example_0608/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

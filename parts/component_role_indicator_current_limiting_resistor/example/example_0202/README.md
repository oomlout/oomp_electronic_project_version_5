<!-- atlas-category:start -->
# LED current-limiting resistor · FTDI Smart Basic

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0202 · 40d394

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_ftdi_smart_basic_ftdi_smart_basic_current/README.md) · [Board pattern](../../../board_pattern_usb_uart_multiplexer/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ftdi_smart_basic_ftdi_smart_basic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 1K | 1 → Net-(D1-PadA), 2 → 3.3V | Only D1 and R2 share Net-(D1-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0500/README.md) |
| R1 | 1K | 1 → Net-(D2-PadA), 2 → 3.3V | Only D2 and R1 share Net-(D2-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0502/README.md) |
| R5 | 1K | 1 → GND, 2 → Net-(D4-PadC) | Only D4 and R5 share Net-(D4-PadC) | [B3](../../../functional_block_indicator_activity/example/example_0501/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

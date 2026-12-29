<!-- atlas-category:start -->
# LED current-limiting resistor · Serial Basic CH340C

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0690 · d44969

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_serial_basic_breakout_ch340_c_serial_basic_ch340_c_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0021/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_serial_basic_breakout_ch340_c_serial_basic_ch340_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 1k | 1 → Net-(LED1-PadA), 2 → 3.3V | Only LED1 and R6 share Net-(LED1-PadA) | [B6](../../../functional_block_indicator_activity_dual_direct/example/example_0001/README.md) |
| R5 | 1k | 1 → Net-(LED2-PadA), 2 → 3.3V | Only LED2 and R5 share Net-(LED2-PadA) | [B6](../../../functional_block_indicator_activity_dual_direct/example/example_0001/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

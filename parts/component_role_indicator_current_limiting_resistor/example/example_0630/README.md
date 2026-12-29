<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Cypress USBUART BOB

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0630 · c0bf4b

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_usb_uart_serial_breakout_cy7_c65213_spark_fun_cypress_usbuart_bob_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_usb_uart_serial_breakout_cy7_c65213_spark_fun_cypress_usbuart_bob_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 1K | 1 → Net-(D1-PadA), 2 → VCCIO | Only D1 and R3 share Net-(D1-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0828/README.md) |
| R4 | 1K | 1 → Net-(D2-PadA), 2 → VCCIO | Only D2 and R4 share Net-(D2-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0827/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

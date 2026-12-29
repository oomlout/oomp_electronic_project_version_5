<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun USB RS485 Converter

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0394 · 7b2ba0

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_usb_rs_485_converter_spark_fun_usb_rs485_converter_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_bridge/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_usb_rs_485_converter_spark_fun_usb_rs485_converter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 330 | 1 → Net-(LED1-PadA), 2 → VCC | Only LED1 and R1 share Net-(LED1-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0646/README.md) |
| R2 | 330 | 1 → Net-(LED2-PadA), 2 → VCC | Only LED2 and R2 share Net-(LED2-PadA) | [B1](../../../functional_block_indicator_activity/example/example_0644/README.md) |
| R3 | 330 | 1 → Net-(LED3-PadA), 2 → RTS | Only LED3 and R3 share Net-(LED3-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0645/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

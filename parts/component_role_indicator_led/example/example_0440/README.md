<!-- atlas-category:start -->
# Indicator LED · Spark Fun USB RS485 Converter

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0440 · 7b2ba0

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_usb_rs_485_converter_spark_fun_usb_rs485_converter_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_bridge/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_usb_rs_485_converter_spark_fun_usb_rs485_converter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | Red | A → Net-(LED1-PadA), C → TXLED | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0646/README.md) |
| LED2 | Green | A → Net-(LED2-PadA), C → RXLED | Two-terminal LED in an indicator circuit | [B1](../../../functional_block_indicator_activity/example/example_0644/README.md) |
| LED3 | Green | A → Net-(LED3-PadA), C → GND | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0645/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

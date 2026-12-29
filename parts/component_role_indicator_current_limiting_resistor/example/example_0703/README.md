<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Serial USB Adapter i Pod Nike

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0703 · d7f939

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_serial_usb_adapter_nike_i_pod_spark_fun_serial_usb_adapter_i_pod_nike_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0022/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_serial_usb_adapter_nike_i_pod_spark_fun_serial_usb_adapter_i_pod_nike_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 1K | 1 → 5V, 2 → Net-(LED2-PadA) | Only LED2 and R2 share Net-(LED2-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0885/README.md) |
| R3 | 1K | 1 → 5V, 2 → Net-(LED3-PadA) | Only LED3 and R3 share Net-(LED3-PadA) | [B1](../../../functional_block_indicator_activity/example/example_0884/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

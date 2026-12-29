<!-- atlas-category:start -->
# LED current-limiting resistor · usb-sniffer-lite

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0849 · b40781

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_ataradov_usb_sniffer_lite_usb_sniffer_lite_current/README.md) · [Board pattern](../../../board_pattern_interface_bus_analyzer/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_ataradov_usb_sniffer_lite_usb_sniffer_lite_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 10K | 1 → Net-(LED1-A), 2 → +3V3 | Only LED1 and R5 share Net-(LED1-A) | [B9](../../../functional_block_indicator_status/example/example_0437/README.md) |
| R6 | 10K | 1 → Net-(LED2-A), 2 → /LED_R | Only LED2 and R6 share Net-(LED2-A) | [B9](../../../functional_block_indicator_status/example/example_0437/README.md) |
| R7 | 10K | 1 → Net-(LED3-A), 2 → /LED_O | Only LED3 and R7 share Net-(LED3-A) | [B9](../../../functional_block_indicator_status/example/example_0437/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# LED current-limiting resistor · pt1

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0813 · fad230

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_electrolama_pt1_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_hub/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_electrolama_pt1_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 2k2 | 1 → Net-(LED1-PadA), 2 → VUSB_SW_OUT | Only LED1 and R4 share Net-(LED1-PadA) | [B2](../../../functional_block_indicator_status_power/example/example_0140/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

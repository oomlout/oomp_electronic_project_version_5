<!-- atlas-category:start -->
# LED current-limiting resistor · HDMI-Display_v11

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0857 · dce910

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/README.md) · [Board pattern](../../../board_pattern_display_hdmi/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R18 | 4k7 | 1 → LED1, 2 → Net-(LED1-PadA) | Only LED1 and R18 share Net-(LED1-PadA) | [B13](../../../functional_block_indicator_status/example/example_0447/README.md) |
| R19 | 4k7 | 1 → LED2, 2 → Net-(LED2-PadA) | Only LED2 and R19 share Net-(LED2-PadA) | [B13](../../../functional_block_indicator_status/example/example_0447/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

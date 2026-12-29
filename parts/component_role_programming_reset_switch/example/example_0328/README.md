<!-- atlas-category:start -->
# Reset switch · usb-sniffer-lite

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0328 · b40781

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_ataradov_usb_sniffer_lite_usb_sniffer_lite_current/README.md) · [Board pattern](../../../board_pattern_interface_bus_analyzer/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_ataradov_usb_sniffer_lite_usb_sniffer_lite_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SW1 | TactSwitch | 1 → /RESET, 2 → GND | Switch connects reset to GND | [B8](../../../functional_block_programming_debugger/example/example_0002/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

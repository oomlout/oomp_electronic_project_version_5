<!-- atlas-category:start -->
# USB data-line protection device · HDMI-Display_v11

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB data-line protection device](../../README.md)

component_role_connector_usb_data_line_protection · example_0023 · dce910

Diverts transient energy away from the data interface.

[Board overview](../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/README.md) · [Board pattern](../../../board_pattern_display_hdmi/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB data-line protection device principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | D_ESD5V3U2U-03F | 1 → USBD_P, 2 → USBD_N, 3 → GND | Protection device name, data pair and return | [B7](../../../functional_block_connector_usb_micro_b/example/example_0006/README.md) |

Verify the protected lines, clamp path and device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

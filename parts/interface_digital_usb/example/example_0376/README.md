<!-- atlas-category:start -->
# USB data · HDMI-Display_v11

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0376 · dce910

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/README.md) · [Board pattern](../../../board_pattern_display_hdmi/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 52 × 52 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | D_ESD5V3U2U-03F | 1 → USBD_P, 2 → USBD_N | Signal names on the same device | [B7](../../../functional_block_connector_usb_micro_b/example/example_0006/README.md) |
| IC4 | ATMEGA32U4-MU | 3 → D_N, 4 → D_P | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller/example/example_0010/README.md) |
| USB0 | USB-MICROB | D+ → USBD_P, D- → USBD_N | Signal names on the same connector | [B7](../../../functional_block_connector_usb_micro_b/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on HDMI-Display_v11](summary.svg)](summary.svg)
<!-- atlas-category:end -->

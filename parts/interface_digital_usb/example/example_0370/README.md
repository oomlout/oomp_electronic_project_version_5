<!-- atlas-category:start -->
# USB data · usb-sniffer-lite

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0370 · b40781

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_ataradov_usb_sniffer_lite_usb_sniffer_lite_current/README.md) · [Board pattern](../../../board_pattern_interface_bus_analyzer/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_ataradov_usb_sniffer_lite_usb_sniffer_lite_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.434 × 18.796 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC2 | RP2040 | 13 → /TARGET_DP, 14 → /TARGET_DM | Signal names on the same device | [B1](../../../functional_block_controller_microcontroller_rp2040/example/example_0026/README.md) |
| IC5 | FE8.1 | 1 → /TARGET_DM, 2 → /TARGET_DP, 7 → /RP2040_DM, 8 → /RP2040_DP, 10 → /USB_DM, 11 → /USB_DP | Signal names on the same device | [B2](../../../functional_block_communication_usb_hub/example/example_0005/README.md) |
| J1 | USB-C | D+1 → /USB_DP, D+2 → /USB_DP, D-1 → /USB_DM, D-2 → /USB_DM | Signal names on the same connector | [B3](../../../functional_block_connector_usb_type_c/example/example_0011/README.md) |
| J2 | USB-A | D+ → /TARGET_DP, D- → /TARGET_DM | Signal names on the same connector | [B4](../../../functional_block_connector_usb_type_a/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on usb-sniffer-lite](summary.svg)](summary.svg)
<!-- atlas-category:end -->

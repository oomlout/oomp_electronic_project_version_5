<!-- atlas-category:start -->
# USB data · Artemis Dev Kit

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0229 · a081ce

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_artemis/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 93.98 × 38.1 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D6 | PRTR5V0U2F | 1 → USB_D-_R, 3 → USB_D+_R | Signal names on the same device | [B51](../../../functional_block_protection_transient_suppression/example/example_0076/README.md) |
| J1 | USB | A6 → USB_D+_R, A7 → USB_D-_R, B6 → USB_D+_R, B7 → USB_D-_R | Signal names on the same connector | [B1](../../../functional_block_connector_usb/example/example_0309/README.md) |
| U1 | DAPLINK_KL26Z128VFM4 | 3 → USB_D+_P, 4 → USB_D-_P | Signal names on the same device | [B50](../../../functional_block_programming_debug_controller/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Artemis Dev Kit](summary.svg)](summary.svg)
<!-- atlas-category:end -->

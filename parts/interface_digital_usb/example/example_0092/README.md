<!-- atlas-category:start -->
# USB data · ch55x Reboot Tool

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0092 · 3cfcf5

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_adafruit_ch55xduino_ch55x_reboot_tool_current/README.md) · [Board pattern](../../../board_pattern_programmer_usb/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_ch55xduino_ch55x_reboot_tool_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 40.64 × 33.02 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC3 | 74AHCT1G08DCK | 1 → TAR_D-, 2 → TAR_D+ | Signal names on the same device | [B19](../../../functional_block_logic_and_gate/example/example_0001/README.md) |
| U2 | CH552G | 12 → USB_D+, 13 → USB_D- | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_ch552/example/example_0001/README.md) |
| USB1 | ZX62-B-5PA | 2 → USB_D-, 3 → USB_D+ | Signal names on the same connector | [B16](../../../functional_block_connector_usb/example/example_0042/README.md) |
| USB2 | ZX62-B-5PA | 2 → TAR_COMP_D-, 3 → TAR_COMP_D+ | Signal names on the same connector | [B17](../../../functional_block_connector_usb/example/example_0043/README.md) |
| USB3 | 292303-1 | 2 → PERI_D-, 3 → PERI_D+ | Signal names on the same connector | [B14](../../../functional_block_connector_usb/example/example_0040/README.md) |
| USB4 | ZX62-B-5PA | 2 → TAR_D-, 3 → TAR_D+ | Signal names on the same connector | [B18](../../../functional_block_connector_usb/example/example_0044/README.md) |
| USB5 | 292303-1 | 2 → TAR_D-, 3 → TAR_D+ | Signal names on the same connector | [B15](../../../functional_block_connector_usb/example/example_0041/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on ch55x Reboot Tool](summary.svg)](summary.svg)
<!-- atlas-category:end -->

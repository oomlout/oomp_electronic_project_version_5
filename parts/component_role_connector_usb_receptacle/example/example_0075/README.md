<!-- atlas-category:start -->
# USB receptacle · ch55x Reboot Tool

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0075 · 3cfcf5

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_adafruit_ch55xduino_ch55x_reboot_tool_current/README.md) · [Board pattern](../../../board_pattern_programmer_usb/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_ch55xduino_ch55x_reboot_tool_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| USB1 | ZX62-B-5PA | 1 → VBUS, 2 → USB_D-, 3 → USB_D+, 5 → GND | USB connector candidate with data pair | [B16](../../../functional_block_connector_usb/example/example_0042/README.md) |
| USB2 | ZX62-B-5PA | 1 → VBUS_COMP, 2 → TAR_COMP_D-, 3 → TAR_COMP_D+, 5 → GND | USB connector candidate with data pair | [B17](../../../functional_block_connector_usb/example/example_0043/README.md) |
| USB4 | ZX62-B-5PA | 1 → VBUS_TAR, 2 → TAR_D-, 3 → TAR_D+, 5 → GND | USB connector candidate with data pair | [B18](../../../functional_block_connector_usb/example/example_0044/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

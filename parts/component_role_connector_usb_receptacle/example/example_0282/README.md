<!-- atlas-category:start -->
# USB receptacle · stm32_board

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0282 · 7ba59d

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_devnithw_stm32_devboard_stm32_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_stm32/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_devnithw_stm32_devboard_stm32_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB_B_Micro | 1 → VBUS, 2 → /USB_D-, 3 → /USB_D+, 5 → GND | USB connector candidate with data pair | [B2](../../../functional_block_connector_usb_micro_b/example/example_0002/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

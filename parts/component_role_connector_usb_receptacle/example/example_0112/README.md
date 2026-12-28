<!-- atlas-category:start -->
# USB receptacle · ESP32

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0112 · 63cfd7

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_esp32_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_esp32_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB_C_Receptacle_USB2.0 | A1 → GND, A4 → VBUS, A5 → /CC1, A6 → /USB_D+, A7 → /USB_D-, A9 → VBUS, B1 → GND, B4 → VBUS, B5 → /CC2, B6 → /USB_D+, B7 → /USB_D-, B9 → VBUS, SH → GND, A12 → GND, B12 → GND | USB connector candidate with data pair | [B13](../../../functional_block_connector_usb/example/example_0177/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

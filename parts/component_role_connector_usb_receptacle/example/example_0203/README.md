<!-- atlas-category:start -->
# USB receptacle · ESP32S3

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0203 · b2b6b3

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_esp32s3_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_esp32s3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB_C_Receptacle_USB2.0 | A1 → GND, A4 → /VBUS1, A5 → /CC1_1, A6 → /USB1_D+, A7 → /USB1_D-, A9 → /VBUS1, B1 → GND, B4 → /VBUS1, B5 → /CC2_1, B6 → /USB1_D+, B7 → /USB1_D-, B9 → /VBUS1, S1 → GND, A12 → GND, B12 → GND | USB connector candidate with data pair | [B1](../../../functional_block_connector_usb/example/example_0178/README.md) |
| J2 | USB_C_Receptacle_USB2.0 | A1 → GND, A4 → /VBUS2, A5 → /CC1_2, A6 → /USB2_D+, A7 → /USB2_D-, A9 → /VBUS2, B1 → GND, B4 → /VBUS2, B5 → /CC2_2, B6 → /USB2_D+, B7 → /USB2_D-, B9 → /VBUS2, S1 → GND, A12 → GND, B12 → GND | USB connector candidate with data pair | [B2](../../../functional_block_connector_usb/example/example_0179/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

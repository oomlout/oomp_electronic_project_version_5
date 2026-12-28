<!-- atlas-category:start -->
# USB receptacle · STM32F103 Bluepill

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0230 · d245e1

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_stm32f103_bluepill_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_stm32/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_stm32f103_bluepill_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB_C_Receptacle_USB2.0 | A1 → GND, A4 → +5V, A5 → /CC1, A6 → /USB_D+, A7 → /USB_D-, A9 → +5V, B1 → GND, B4 → +5V, B5 → /CC2, B6 → /USB_D+, B7 → /USB_D-, B9 → +5V, S1 → GND, A12 → GND, B12 → GND | USB connector candidate with data pair | [B1](../../../functional_block_connector_usb/example/example_0181/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

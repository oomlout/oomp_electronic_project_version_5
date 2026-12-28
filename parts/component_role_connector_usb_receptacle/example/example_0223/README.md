<!-- atlas-category:start -->
# USB receptacle · ATmega328P Arduino Uno

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0223 · c82784

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_uno_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_atmega328p/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_uno_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB_C_Receptacle_USB2.0 | A1 → GND, A4 → /Vbus, A5 → /cc1, A6 → /USB_D+, A7 → /USB_D-, A9 → /Vbus, B1 → GND, B4 → /Vbus, B5 → /cc2, B6 → /USB_D+, B7 → /USB_D-, B9 → /Vbus, S1 → GND, A12 → GND, B12 → GND | USB connector candidate with data pair | [B1](../../../functional_block_connector_usb/example/example_0180/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

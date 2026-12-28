<!-- atlas-category:start -->
# USB receptacle · Black Board Artemis ATP

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0091 · 4be990

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_black_board_artemis_atp_black_board_artemis_atp_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_black_board_artemis_atp_black_board_artemis_atp_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J5 | USB Female Type C Connector | A5 → CC1, A6 → D+, A7 → D-, B5 → CC2, B6 → D+, B7 → D-, GND → GND, GND2 → GND, SHLD1 → SHLD, SHLD2 → SHLD, SHLD3 → SHLD, SHLD4 → SHLD, SHLD5 → SHLD, SHLD6 → SHLD, SHLD7 → SHLD, SHLD8 → SHLD, VBUS1 → VUSB, VBUS2 → VUSB | USB connector candidate with data pair | [B42](../../../functional_block_connector_usb/example/example_0308/README.md) |
| JP14 | USB_SOLDER_PADS | D+ → D+, D- → D-, GND → GND, VBUS → VUSB | USB connector candidate with data pair | [B43](../../../functional_block_connector_usb_solder_pads/example/example_0001/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

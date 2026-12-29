<!-- atlas-category:start -->
# USB receptacle · PoE to USB-C PD adapter

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0279 · 2579e6

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/README.md) · [Board pattern](../../../board_pattern_power_converter_usb_pd/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | USB-C_GCT_USB4105-GF-A | A1 → GND, A4 → /USB Power Delivery and Ethernet output/IN-, A5 → /USB Power Delivery and Ethernet output/C1_CC1, A6 → /FTDI USB-I2C converter/D+, A7 → /FTDI USB-I2C converter/D-, A9 → /USB Power Delivery and Ethernet output/IN-, B1 → GND, B4 → /USB Power Delivery and Ethernet output/IN-, B5 → /USB Power Delivery and Ethernet output/C1_CC2, B6 → /FTDI USB-I2C converter/D+, B7 → /FTDI USB-I2C converter/D-, B9 → /USB Power Delivery and Ethernet output/IN-, SH → Net-(FB1-Pad1), A12 → GND, B12 → GND | USB connector candidate with data pair | [B11](../../../functional_block_connector_usb_type_c/example/example_0007/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

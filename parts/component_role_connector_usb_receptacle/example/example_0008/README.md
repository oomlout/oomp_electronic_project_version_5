<!-- atlas-category:start -->
# USB receptacle · Micro Mod Datalogging Carrier Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0008 · 0833c8

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_data_logging_carrier_micro_mod_datalogging_carrier_board_current/README.md) · [Board pattern](../../../board_pattern_carrier_micromod/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_data_logging_carrier_micro_mod_datalogging_carrier_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB_C_2-LAYER_PADS | A5 → N$10, A6 → USB_D+, A7 → USB_D-, B5 → N$11, B6 → USB_D+, B7 → USB_D-, GND → GND, GND2 → GND, VBUS1 → V_USB, VBUS2 → V_USB | USB connector candidate with data pair | [B1](../../../functional_block_connector_usb/example/example_0345/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

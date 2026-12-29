<!-- atlas-category:start -->
# USB receptacle · CO2-Ampel-Pro_v12

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0287 · b15559

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_carbon_dioxide/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB-C-S | A5 → CC1, A6 → USB_P, A7 → USB_N, B5 → CC2, B6 → USB_P, B7 → USB_N, GND → GND, S@1 → SHLD, S@2 → SHLD, S@3 → SHLD, S@4 → SHLD, S@5 → SHLD, S@6 → SHLD, S@7 → SHLD, S@8 → SHLD, S@9 → SHLD, GND2 → GND, VBUS → VBUS, VBUS2 → VBUS | USB connector candidate with configuration channel | [B2](../../../functional_block_connector_usb_type_c/example/example_0030/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

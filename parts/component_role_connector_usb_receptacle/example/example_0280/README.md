<!-- atlas-category:start -->
# USB receptacle · USB-C Power Delivery Adapter

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0280 · 34464a

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_antmicro_usb_c_power_adapter_usb_c_power_adapter_current/README.md) · [Board pattern](../../../board_pattern_power_converter_usb_pd/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_antmicro_usb_c_power_adapter_usb_c_power_adapter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB-C_GCT_USB4105-GF-A | A1 → GND, A4 → VBUS, A5 → /USB PD/CC1, A9 → VBUS, B1 → GND, B4 → VBUS, B5 → /USB PD/CC2, B9 → VBUS, SH → GND, A12 → GND, B12 → GND | USB connector candidate with configuration channel | [B1](../../../functional_block_connector_usb_type_c/example/example_0006/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

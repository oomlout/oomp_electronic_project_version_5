<!-- atlas-category:start -->
# USB receptacle · Spark Fun RTK Facet External Connector

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0033 · 173bc5

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_external_connector_current/README.md) · [Board pattern](../../../board_pattern_interface_rtk_adapter/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_external_connector_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J5 | USB_C_Receptacle | S → GND, A5 → Net-(J5-CC1), A6 → USB_DP, A7 → USB_DM, B5 → Net-(J5-CC2), B6 → USB_DP, B7 → USB_DM, GND → GND, VBUS → Net-(JP0-A) | USB connector candidate with data pair | [B11](../../../functional_block_connector_usb/example/example_0201/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

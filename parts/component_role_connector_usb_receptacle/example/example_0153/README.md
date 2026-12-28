<!-- atlas-category:start -->
# USB receptacle · Spark Fun RTK Facet External Connector

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0153 · 8bb00f

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_connector_spark_fun_rtk_facet_external_connector_current/README.md) · [Board pattern](../../../board_pattern_interface_rtk_adapter/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_connector_spark_fun_rtk_facet_external_connector_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J5 | u-blox USB | A5 → CC1, A6 → USB1_D_P, A7 → USB1_D_M, B5 → CC2, B6 → USB1_D_P, B7 → USB1_D_M, GND → GND, GND2 → GND, SHLD1 → GND, SHLD2 → GND, SHLD3 → GND, SHLD4 → GND, VBUS1 → VIN, VBUS2 → VIN | USB connector candidate with data pair | [B11](../../../functional_block_connector_usb/example/example_0293/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

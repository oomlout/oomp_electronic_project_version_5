<!-- atlas-category:start -->
# USB receptacle · Spark Fun RTK Express Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0276 · fd6c1b

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_express_plus_spark_fun_rtk_express_plus_current/README.md) · [Board pattern](../../../board_pattern_gnss_rtk/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_express_plus_spark_fun_rtk_express_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J5 | USB Female Type C Connector | A5 → CC1, A6 → UNP_D+, A7 → UNP_D-, B5 → CC2, B6 → UNP_D+, B7 → UNP_D-, GND → GND, GND2 → GND, SHLD1 → GND, SHLD2 → GND, SHLD3 → GND, SHLD4 → GND, VBUS1 → Net-(J5-VBUS-PadVBUS1), VBUS2 → Net-(J5-VBUS-PadVBUS1) | USB connector candidate with data pair | [B1](../../../functional_block_connector_usb/example/example_0295/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

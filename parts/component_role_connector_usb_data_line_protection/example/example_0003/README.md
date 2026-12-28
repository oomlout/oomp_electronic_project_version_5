<!-- atlas-category:start -->
# USB data-line protection device · Spark Fun RTK Facet External Connector

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB data-line protection device](../../README.md)

component_role_connector_usb_data_line_protection · example_0003 · 173bc5

Diverts transient energy away from the data interface.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_external_connector_current/README.md) · [Board pattern](../../../board_pattern_interface_rtk_adapter/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_external_connector_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB data-line protection device principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | DT1042-04SO | 2 → GND, 4 → USB_DM, 5 → Net-(D1-VCC), 6 → USB_DP | Protection device name, data pair and return | [B14](../../../functional_block_protection_transient_suppression/example/example_0029/README.md) |

Verify the protected lines, clamp path and device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

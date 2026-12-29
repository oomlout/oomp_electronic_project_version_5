<!-- atlas-category:start -->
# USB data-line protection device · Spark Fun Digi XBee Explorer USB C

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB data-line protection device](../../README.md)

component_role_connector_usb_data_line_protection · example_0009 · 565d7b

Diverts transient energy away from the data interface.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_explorer_usb_c_spark_fun_digi_xbee_explorer_usb_c_current/README.md) · [Board pattern](../../../board_pattern_adapter_carrier/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_explorer_usb_c_spark_fun_digi_xbee_explorer_usb_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB data-line protection device principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U5 | ESD Diode | 2 → GND, 4 → D-, 5 → VIN, 6 → D+ | Protection device name, data pair and return | [B32](../../../functional_block_protection_transient_suppression/example/example_0049/README.md) |

Verify the protected lines, clamp path and device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

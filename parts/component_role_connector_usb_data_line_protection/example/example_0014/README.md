<!-- atlas-category:start -->
# USB data-line protection device · Spark Fun Digi XBee Development Board

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB data-line protection device](../../README.md)

component_role_connector_usb_data_line_protection · example_0014 · 938029

Diverts transient energy away from the data interface.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_development_board_spark_fun_digi_xbee_development_board_current/README.md) · [Board pattern](../../../board_pattern_adapter_carrier/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_development_board_spark_fun_digi_xbee_development_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB data-line protection device principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | ESD Diode | 2 → GND, 4 → DIRECT_D-, 5 → V_USB_2, 6 → DIRECT_D+ | Protection device name, data pair and return | [B50](../../../functional_block_protection_transient_suppression/example/example_0074/README.md) |
| U5 | ESD Diode | 2 → GND, 4 → D-, 5 → V_USB, 6 → D+ | Protection device name, data pair and return | [B51](../../../functional_block_protection_transient_suppression/example/example_0075/README.md) |

Verify the protected lines, clamp path and device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

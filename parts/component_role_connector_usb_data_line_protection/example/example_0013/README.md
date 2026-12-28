<!-- atlas-category:start -->
# USB data-line protection device · SparkFun Allband GNSS RTK Breakout - ZED-X20P (Qwiic)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB data-line protection device](../../README.md)

component_role_connector_usb_data_line_protection · example_0013 · 7b8ce7

Diverts transient energy away from the data interface.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_zed_x20_p_spark_fun_gnss_zed_x20_p_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_zed_x20_p_spark_fun_gnss_zed_x20_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB data-line protection device principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | DT1042-04SO | 1 → USB_D+, 2 → GND, 3 → USB_D-, 4 → USB_D-, 5 → VUSB, 6 → USB_D+ | Protection device name, data pair and return | [B37](../../../functional_block_protection_transient_suppression/example/example_0059/README.md) |

Verify the protected lines, clamp path and device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# USB data-line protection device · GNSS Flex Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB data-line protection device](../../README.md)

component_role_connector_usb_data_line_protection · example_0008 · 440156

Diverts transient energy away from the data interface.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_flex_breakout_gnss_flex_breakout_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_flex_breakout_gnss_flex_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB data-line protection device principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D17 | DT1042-04SO | 1 → USB2_D-, 2 → GND, 3 → USB2_D+, 4 → USB2_D+, 5 → VUSB2, 6 → USB2_D- | Protection device name, data pair and return | [B66](../../../functional_block_protection_esd/example/example_0013/README.md) |

Verify the protected lines, clamp path and device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# USB data · SparkFun Allband GNSS RTK Breakout - ZED-X20P (Qwiic)

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0177 · 7b8ce7

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_zed_x20_p_spark_fun_gnss_zed_x20_p_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_zed_x20_p_spark_fun_gnss_zed_x20_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.18 × 43.18 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB_C_Receptacle | A6 → USB_D+, A7 → USB_D-, B6 → USB_D+, B7 → USB_D- | Signal names on the same connector | [B2](../../../functional_block_connector_usb/example/example_0282/README.md) |
| U1 | DT1042-04SO | 1 → USB_D+, 3 → USB_D-, 4 → USB_D-, 6 → USB_D+ | Signal names on the same device | [B37](../../../functional_block_protection_transient_suppression/example/example_0059/README.md) |
| U5 | ZED-X20P | 39 → USB_D-, 40 → USB_D+ | Signal names on the same device | [B23](../../../functional_block_communication_gnss/example/example_0013/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on SparkFun Allband GNSS RTK Breakout - ZED-X20P (Qwiic)](summary.svg)](summary.svg)
<!-- atlas-category:end -->

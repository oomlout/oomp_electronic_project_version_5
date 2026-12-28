<!-- atlas-category:start -->
# USB data · Spark Fun RTK Facet External Connector

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0199 · 8bb00f

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_connector_spark_fun_rtk_facet_external_connector_current/README.md) · [Board pattern](../../../board_pattern_interface_rtk_adapter/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_connector_spark_fun_rtk_facet_external_connector_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 53 × 23 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D6 | PRTR5V0U2F | 1 → USB1_D_M, 3 → USB1_D_P, 4 → USB_DP, 6 → USB_DM | Signal names on the same device | [B14](../../../functional_block_protection_transient_suppression/example/example_0064/README.md) |
| J5 | u-blox USB | A6 → USB1_D_P, A7 → USB1_D_M, B6 → USB1_D_P, B7 → USB1_D_M | Signal names on the same connector | [B11](../../../functional_block_connector_usb/example/example_0293/README.md) |
| J6 | FPC_12_0.5MM_BACKFLIP | 5 → USB_DM, 6 → USB_DP | Signal names on the same connector | [B6](../../../functional_block_connector_flex/example/example_0026/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Spark Fun RTK Facet External Connector](summary.svg)](summary.svg)
<!-- atlas-category:end -->

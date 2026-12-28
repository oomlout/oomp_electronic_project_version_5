<!-- atlas-category:start -->
# USB data · Spark Fun RTK Express Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0362 · fd6c1b

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_express_plus_spark_fun_rtk_express_plus_current/README.md) · [Board pattern](../../../board_pattern_gnss_rtk/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_express_plus_spark_fun_rtk_express_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.199 × 110.14 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D2 | PRTR5V0U2F | 4 → D+1, 6 → D-1 | Signal names on the same device | [B86](../../../functional_block_protection_transient_suppression/example/example_0110/README.md) |
| D6 | PRTR5V0U2F | 1 → UNP_D-, 3 → UNP_D+, 4 → D+, 6 → D- | Signal names on the same device | [B87](../../../functional_block_protection_transient_suppression/example/example_0111/README.md) |
| J5 | USB Female Type C Connector | A6 → UNP_D+, A7 → UNP_D-, B6 → UNP_D+, B7 → UNP_D- | Signal names on the same connector | [B1](../../../functional_block_connector_usb/example/example_0295/README.md) |
| U6 | CH340C | 5 → D+1, 6 → D-1 | Signal names on the same device | [B54](../../../functional_block_communication_usb_uart_ch340/example/example_0025/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Spark Fun RTK Express Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->

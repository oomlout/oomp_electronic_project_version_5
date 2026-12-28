<!-- atlas-category:start -->
# USB data · Spark Fun RTK Facet L Band Main

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0302 · d0f9d9

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_l_band_main_current/README.md) · [Board pattern](../../../board_pattern_gnss_rtk/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_l_band_main_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 59.5 × 43 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J18 | FPC_12_0.5MM_BACKFLIP | 7 → USB_DP, 8 → USB_DM | Signal names on the same connector | [B92](../../../functional_block_connector_flex/example/example_0030/README.md) |
| U6 | CH340C | 5 → ESP_DP, 6 → ESP_DM | Signal names on the same device | [B83](../../../functional_block_communication_usb_uart_ch340/example/example_0028/README.md) |
| U8 | USB251XB | 1 → ZED_DM, 2 → ZED_DP, 3 → ESP_DM, 4 → ESP_DP, 6 → NEO_DM, 7 → NEO_DP | Signal names on the same device | [B82](../../../functional_block_communication_usb_hub/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Spark Fun RTK Facet L Band Main](summary.svg)](summary.svg)
<!-- atlas-category:end -->

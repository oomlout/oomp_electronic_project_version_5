<!-- atlas-category:start -->
# USB data · Spark Fun RTK EVK

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0004 · 01de2e

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_evk_spark_fun_rtk_evk_current/README.md) · [Board pattern](../../../board_pattern_gnss_reference_station/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_evk_spark_fun_rtk_evk_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 151.765 × 101.6 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D10 | ESD Diode | 1 → D+, 3 → D- | Signal names on the same device | [B53](../../../functional_block_analog_diode/example/example_0327/README.md) |
| D8 | ESD Diode | 1 → D+_UBLOX, 3 → D-_UBLOX | Signal names on the same device | [B55](../../../functional_block_analog_diode/example/example_0329/README.md) |
| J1 | USB_C_4-LAYER_PADS | A6 → D+, A7 → D-, B6 → D+, B7 → D- | Signal names on the same connector | [B2](../../../functional_block_connector_usb/example/example_0182/README.md) |
| J6 | USB_C_4-LAYER_PADS | A6 → D+_UBLOX, A7 → D-_UBLOX, B6 → D+_UBLOX, B7 → D-_UBLOX | Signal names on the same connector | [B5](../../../functional_block_connector_usb/example/example_0183/README.md) |
| U15 | USB251XB_USB2514B | 1 → D-_LARA, 2 → D+_LARA, 3 → D-_ZED, 4 → D+_ZED, 6 → D-_NEO, 7 → D+_NEO | Signal names on the same device | [B125](../../../functional_block_communication_usb_hub/example/example_0002/README.md) |
| U2 | CH340C | 5 → D+, 6 → D- | Signal names on the same device | [B126](../../../functional_block_communication_usb_uart_ch340/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Spark Fun RTK EVK](summary.svg)](summary.svg)
<!-- atlas-category:end -->

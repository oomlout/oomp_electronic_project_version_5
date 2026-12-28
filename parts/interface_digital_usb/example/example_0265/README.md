<!-- atlas-category:start -->
# USB data · Reference Station

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0265 · b441a6

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_reference_station_reference_station_current/README.md) · [Board pattern](../../../board_pattern_gnss_reference_station/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_reference_station_reference_station_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 151.765 × 101.6 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D10 | ESD Diode | 1 → D+, 3 → D- | Signal names on the same device | [B37](../../../functional_block_analog_diode/example/example_0519/README.md) |
| D8 | ESD Diode | 1 → D+_ZED, 3 → D-_ZED | Signal names on the same device | [B39](../../../functional_block_analog_diode/example/example_0521/README.md) |
| J1 | USB_C_4-LAYER_PADS | A6 → D+, A7 → D-, B6 → D+, B7 → D- | Signal names on the same connector | [B1](../../../functional_block_connector_usb/example/example_0325/README.md) |
| J6 | USB_C_4-LAYER_PADS | A6 → D+_ZED, A7 → D-_ZED, B6 → D+_ZED, B7 → D-_ZED | Signal names on the same connector | [B3](../../../functional_block_connector_usb/example/example_0327/README.md) |
| U2 | CH340C | 5 → D+, 6 → D- | Signal names on the same device | [B98](../../../functional_block_communication_usb_uart_ch340/example/example_0032/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Reference Station](summary.svg)](summary.svg)
<!-- atlas-category:end -->

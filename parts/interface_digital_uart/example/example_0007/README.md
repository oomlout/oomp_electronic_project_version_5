<!-- atlas-category:start -->
# UART · Spark Fun Watershed Monitor

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0007 · 02bc7c

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_watershed_monitor_spark_fun_watershed_monitor_current/README.md) · [Board pattern](../../../board_pattern_data_logger_environment/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_watershed_monitor_spark_fun_watershed_monitor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 63.5 × 63.5 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | ESP-WROOM-3232D | 4 → ESP_I36/GPS_TX, 34 → ESP_IO3/ESP_RX, 35 → ESP_IO1/ESP_TX | Signal names on the same device | [B10](../../../functional_block_controller_microcontroller_esp32/example/example_0037/README.md) |
| U8 | CH340C | 2 → ESP_IO3/ESP_RX, 3 → ESP_IO1/ESP_TX | Signal names on the same device | [B61](../../../functional_block_communication_usb_uart_ch340/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun Watershed Monitor](summary.svg)](summary.svg)
<!-- atlas-category:end -->

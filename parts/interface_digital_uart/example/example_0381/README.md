<!-- atlas-category:start -->
# UART · SparkFun OpenScale - IoT

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0381 · b49130

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_open_scale_io_t_spark_fun_open_scale_bt_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_load_cell/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_open_scale_io_t_spark_fun_open_scale_bt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 55.88 × 46.99 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J10 | Conn_01x06 | 2 → Interface_TX1, 3 → Interface_RX1 | Signal names on the same connector | [B49](../../../functional_block_connector_header/example/example_2547/README.md) |
| U5 | CH340C | 2 → ESP3/RX0, 3 → ESP1/TX0 | Signal names on the same device | [B37](../../../functional_block_communication_usb_uart_ch340/example/example_0026/README.md) |
| U6 | ESP32-PICO-V3-02 | 27 → TX1, 28 → RX1, 30 → ESP3/RX0, 31 → ESP1/TX0 | Signal names on the same device | [B10](../../../functional_block_controller_microcontroller_esp32/example/example_0052/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on SparkFun OpenScale - IoT](summary.svg)](summary.svg)
<!-- atlas-category:end -->

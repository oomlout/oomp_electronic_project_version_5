<!-- atlas-category:start -->
# USB data · ESP32 BLDC Motor Driver

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0061 · 2ae693

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_brushless_motor_driver_esp32_bldc_motor_driver_current/README.md) · [Board pattern](../../../board_pattern_driver_bldc/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_brushless_motor_driver_esp32_bldc_motor_driver_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 85.09 × 60.96 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB-C Connector | A6 → D+, A7 → D-, B6 → D+, B7 → D- | Signal names on the same connector | [B4](../../../functional_block_connector_usb/example/example_0213/README.md) |
| U4 | CH340C | 5 → D+, 6 → D- | Signal names on the same device | [B43](../../../functional_block_communication_usb_uart_ch340/example/example_0011/README.md) |
| U5 | ESD Diode | 4 → D+, 6 → D- | Signal names on the same device | [B72](../../../functional_block_protection_transient_suppression/example/example_0034/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on ESP32 BLDC Motor Driver](summary.svg)](summary.svg)
<!-- atlas-category:end -->

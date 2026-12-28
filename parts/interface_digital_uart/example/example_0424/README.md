<!-- atlas-category:start -->
# UART · ADXL345 Eval Board v11

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0424 · ca26dd

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_adxl345_eval_adxl345_eval_board_v11_current/README.md) · [Board pattern](../../../board_pattern_sensor_evaluation_accelerometer/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_adxl345_eval_adxl345_eval_board_v11_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 69.85 × 68.58 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | FT232RLSSOP | 1 → RX-I, 5 → TX-O | Signal names on the same device | [B16](../../../functional_block_communication_usb_uart_ft232/example/example_0016/README.md) |
| JP2 | M04PTH | 3 → RX-I, 4 → TX-O | Signal names on the same connector | [B18](../../../functional_block_connector_header/example/example_2682/README.md) |
| U1 | ATMEGA168 | 30 → RX-I, 31 → TX-O | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_atmega168/example/example_0008/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on ADXL345 Eval Board v11](summary.svg)](summary.svg)
<!-- atlas-category:end -->
